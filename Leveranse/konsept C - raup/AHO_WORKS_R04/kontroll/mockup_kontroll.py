"""R04 mockup and clearance diagnostics; no physical or production release."""
import json,math,itertools
from pathlib import Path
from OCP.TopAbs import TopAbs_SOLID
from OCP.TopExp import TopExp_Explorer
from OCP.TopoDS import TopoDS,TopoDS_Compound
from OCP.BRep import BRep_Builder
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCylinder
from OCP.gp import gp_Trsf,gp_Vec,gp_Ax2,gp_Pnt,gp_Dir
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common,BRepAlgoAPI_Cut
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs
from OCP.IFSelect import IFSelect_RetDone
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
import kontroller_samanstilling as k
HERE=Path(__file__).resolve().parent
names=["shell","chassis","ballast","cell","pcb","led","clip","diffuser"]
src=HERE/"raup_assembly.step"; assert k.blob(src)=="8f574cd0911e608bcc93704c2f49594ab9504197"
ex=TopExp_Explorer(k.load(src),TopAbs_SOLID); placed={}
while ex.More():
    placed[names[len(placed)]]=TopoDS.Solid_s(ex.Current());ex.Next()
assert len(placed)==8
base=k.load_named
ballast=base("ballast_R04")
cell=base("qr_cell")
def load(name):return placed[name] if name in placed else base(name)
def common(a,b):
    ba=k.bbox(a);bb=k.bbox(b)
    if any(ba[i+3]<bb[i]-1e-6 or bb[i+3]<ba[i]-1e-6 for i in range(3)):return 0.
    op=BRepAlgoAPI_Common(a,b)
    if not op.IsDone():raise RuntimeError("boolean")
    s=op.Shape()
    if not s.IsNull() and k.count(s)>0 and not BRepCheck_Analyzer(s).IsValid():raise RuntimeError("invalid common")
    return k.props(s)[0]
def translate(s,dx,dy,dz):
    t=gp_Trsf();t.SetTranslation(gp_Vec(dx,dy,dz))
    return BRepBuilderAPI_Transform(s,t,True).Shape()
def dist(a,b):
    d=BRepExtrema_DistShapeShape(a,b);d.Perform()
    if not d.IsDone():return None
    return d.Value()
def export(shape,name,solids):
    p=HERE/name
    w=STEPControl_Writer();w.Transfer(shape,STEPControl_AsIs)
    if w.Write(str(p))!=IFSelect_RetDone:raise RuntimeError("STEP write")
    re=k.load(p)
    if k.count(re)!=solids or not BRepCheck_Analyzer(re).IsValid():raise RuntimeError("STEP roundtrip failed")
    return {"file":name,"solid_count":k.count(re),"valid":True,"git_blob":k.blob(p)}
def compound(shapes):
    b=BRep_Builder();s=TopoDS_Compound();b.MakeCompound(s)
    for x in shapes:b.Add(s,x)
    return s
def annulus(x,y,z,r,R,h):
    return k.cut(k.cyl(x,y,z,R,h),k.cyl(x,y,z,r,h))
report={"scope":"static digital mockup, not production release","battery":{},"fasteners":[],"exports":[]}
def save(): (HERE/"R04_MOCKUP_RESULTAT.json").write_text(json.dumps(report,indent=2,ensure_ascii=True),encoding="utf-8")
# Export combined actual assembly placement, corrected plate, QR dummy, and 4 foot envelopes.
# Original PCB model remains a PLACEHOLDER, not a selected purchasable controller.
s=[placed["shell"],placed["chassis"],ballast,cell,placed["pcb"],placed["led"],placed["clip"],placed["diffuser"]]+[base("foot"+str(i)) for i in range(1,5)]
report["exports"].append(export(compound(s),"H200_R04_DIGITAL_MOCKUP.step",12));save()
print("MOCKUP",json.dumps(report["exports"]),flush=True)
# Export the 5mm ballast as a plastic fit-check STL, NOT the metal production file.
BRepMesh_IncrementalMesh(ballast,.025,False,.08,True)
w=StlAPI_Writer();w.ASCIIMode=False
p=HERE/"H200_ballast_R04_STRAUMLAUS_PASSFORM.stl"
if not w.Write(ballast,str(p)):raise RuntimeError("STL")
report["exports"].append({"file":p.name,"git_blob":k.blob(p),"use":"plastic mockup only"});save()
# Clearance of the maximum-size cell cylinder, before external contacts/cabling.
for n in ["shell","chassis","pcb","led","clip","diffuser"]:
    report["battery"]["distance_to_"+n+"_mm"]=dist(cell,placed[n])
    print("CLEARANCE",n,report["battery"]["distance_to_"+n+"_mm"],flush=True);save()
# Centered contact-length allowance, only ideal cylinders; no real connector approval.
b=k.bbox(k.rot(placed["cell"],-22)); x=(b[0]+b[3])/2;y=(b[1]+b[4])/2;z=(b[2]+b[5])/2
report["battery"]["centered_contact_envelope"]=[]
for ext in [2,4,6,8,10]:
    L=69.4+ext
    q=k.rot(BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x-L/2,y,z),gp_Dir(1,0,0)),9.45,L).Shape(),22)
    pairs={n:common(q,placed[n]) for n in ["shell","chassis","pcb","led","clip","diffuser"]}
    row={"length_mm":L,"extension_per_end_mm":ext/2,"overlap_mm3":pairs}
    report["battery"]["centered_contact_envelope"].append(row);save();print("LENGTH",json.dumps(row),flush=True)
# Screw candidates: actual Ø3.4 holes, 7mm washer ring, nut envelope, shaft beyond nut.
# Full head cylinder is a clearance envelope, not a purchased screw.
for i,(x,y) in enumerate(k.HOLES,1):
    fast={"hole":i,"xy_mm":[x,y],"parts":{}}
    parts={"shaft":k.cyl(x,y,1.3,1.5,11.4),
           "head_envelope":k.cyl(x,y,-.35,3.0,1.65),
           "washer":annulus(x,y,8.8,1.6,3.5,.5),
           "nut_envelope":annulus(x,y,9.3,1.5,3.2,2.4),
           "socket_clearance":k.cyl(x,y,9.3,4.6,15)}
    others={n:placed[n] for n in ["chassis","shell","pcb","led","clip","diffuser"]}
    others.update({"ballast_R04":ballast,"qr_cell":cell})
    for name,q in parts.items():
        row={n:common(q,s) for n,s in others.items()}
        fast["parts"][name]=row
    seat=annulus(x,y,8.75,1.7,3.5,.05)
    fast["washer_support_area_mm2"]=common(seat,ballast)/.05
    fast["washer_nominal_ring_area_mm2"]=math.pi*(3.5**2-1.7**2)
    report["fasteners"].append(fast);save();print("FASTENER",json.dumps(fast),flush=True)
report["completed"]=True;save();print("COMPLETE",flush=True)

