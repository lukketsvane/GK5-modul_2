"""R04 assembly-position audit; original geometry kept immutable."""
from pathlib import Path
import itertools, math, json, traceback, time
from functools import lru_cache
from OCP.TopAbs import TopAbs_SOLID
from OCP.TopExp import TopExp_Explorer
from OCP.TopoDS import TopoDS
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
import kontroller_samanstilling as k
HERE=Path(__file__).resolve().parent
P=HERE/"R04_MONTERT_RESULTAT.json"
names=["shell","chassis","ballast","cell","pcb","led","clip","diffuser"]
assembly=HERE/"raup_assembly.step"
assert k.blob(assembly)=="8f574cd0911e608bcc93704c2f49594ab9504197"
ex=TopExp_Explorer(k.load(assembly),TopAbs_SOLID)
placed={}
while ex.More():
    if len(placed)>=len(names):raise RuntimeError("Unexpected solid count")
    n=names[len(placed)];placed[n]=TopoDS.Solid_s(ex.Current());ex.Next()
assert len(placed)==8
original_loader=k.load_named
for n,s in placed.items():
    b0=k.bbox(original_loader(n));b1=k.bbox(s)
    dif=[b1[i]-b0[i] for i in range(6)]
    expect=[0,0,3,0,0,3] if n=="shell" else [0]*6
    assert max(abs(a-b) for a,b in zip(dif,expect))<1e-5,(n,dif)
@lru_cache(None)
def load(n):
    return placed[n] if n in placed else original_loader(n)
k.load_named=load
data={"source_commit":k.PIN,"assembly_blob":k.blob(assembly),"method":"actual assembly solids; bbox matches individual source except shell +3mm Z; B-rep common, adaptive + triangulated volume of positives; threshold .01 mm3","threshold_mm3":.01,"parts":[],"assembly_pairs":[],"candidate_pairs":[],"envelope_pairs":[]}
def save():P.write_text(json.dumps(data,indent=2,ensure_ascii=True),encoding="utf-8")
def record(key,row):
    data[key].append(row);save();print(key,json.dumps(row),flush=True)
def pair(a,b):
    try:
        A=load(a);B=load(b)
        if not(BRepCheck_Analyzer(A).IsValid() and BRepCheck_Analyzer(B).IsValid()):
            return {"a":a,"b":b,"status":"INVALID_INPUT"}
        ba=k.bbox(A);bb=k.bbox(B)
        if any(ba[i+3]<bb[i]-1e-6 or bb[i+3]<ba[i]-1e-6 for i in range(3)):
            return {"a":a,"b":b,"status":"DISJOINT_BBOX","overlap_mm3":0.}
        op=BRepAlgoAPI_Common(A,B)
        if not op.IsDone():return {"a":a,"b":b,"status":"BOOLEAN_FAILED"}
        s=op.Shape();v,_=k.props(s)
        if s.IsNull() or k.count(s)==0:return {"a":a,"b":b,"status":"NO_SOLID_COMMON","overlap_mm3":0.}
        if not BRepCheck_Analyzer(s).IsValid():return {"a":a,"b":b,"status":"INVALID_COMMON"}
        # Cross-check any positive common with a tessellated volume; large discrepancies not passed.
        BRepMesh_IncrementalMesh(s,.015,False,.04,True)
        p=GProp_GProps();BRepGProp.VolumeProperties_s(s,p,True,False,True)
        mv=p.Mass()
        if max(abs(v),abs(mv))>.01:
            row={"a":a,"b":b,"status":"OVERLAP" if min(v,mv)>.01 else "VOLUME_UNCERTAIN","overlap_mm3":v,"mesh_overlap_mm3":mv}
            if abs(v-mv)>max(.05,.05*abs(mv)):row["volume_integration_disagreement"]=True
            return row
        return {"a":a,"b":b,"status":"NO_VOLUME_ABOVE_0.01","overlap_mm3":max(0.,v),"mesh_overlap_mm3":mv}
    except Exception as e:return {"a":a,"b":b,"status":"ERROR","error":repr(e)}
for n in names:
    s=load(n);v,c=k.props(s)
    record("parts",{"name":n,"valid":BRepCheck_Analyzer(s).IsValid(),"bbox_mm":k.bbox(s),"adaptive_volume_mm3":v,"center_mm":c})
# Priority: new ballast, oversized COTS and feet before the historical matrix.
for b in names:
    if b=="ballast":continue
    record("candidate_pairs",pair("ballast_R04",b))
for a,bs in [("qr_cell",["chassis","shell","ballast_R04","pcb","led","diffuser","clip"]),("adafruit",["chassis","shell","ballast_R04","cell","led","diffuser","clip"])]:
    for b in bs:record("envelope_pairs",pair(a,b))
for i in range(1,5):
    for a,b in [(f"seat{i}","chassis"),(f"foot{i}","chassis"),(f"foot{i}","shell")]:
        record("envelope_pairs",pair(a,b))
for i in range(1,3):
    for typ,bs in [("shaft",["chassis","ballast_R04"]),("head",["chassis"]),("washer",["chassis","cell","pcb","led","clip","shell","diffuser"]),("nut",["chassis","cell","pcb","led","clip","shell","diffuser"])]:
        for b in bs:record("envelope_pairs",pair(typ+str(i),b))
for a,b in itertools.combinations(names,2):record("assembly_pairs",pair(a,b))
data["completed"]=True;save();print("COMPLETE",flush=True)

