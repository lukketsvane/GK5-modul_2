"""R04, digital B-rep audit. No production release or physical test.
Run with Python + OCP in a folder containing the pinned STEP sources and R03 contour JSON.
The original files are read only. Each pair runs in an isolated process, with a timeout.
"""
from pathlib import Path
import os,sys,json,math,hashlib,subprocess,itertools,time
from OCP.STEPControl import STEPControl_Reader,STEPControl_Writer,STEPControl_AsIs
from OCP.IFSelect import IFSelect_RetDone
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
from OCP.BRepBndLib import BRepBndLib
from OCP.Bnd import Bnd_Box
from OCP.TopAbs import TopAbs_SOLID
from OCP.TopExp import TopExp_Explorer
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common,BRepAlgoAPI_Cut
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCylinder,BRepPrimAPI_MakeBox,BRepPrimAPI_MakePrism
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon,BRepBuilderAPI_MakeFace,BRepBuilderAPI_Transform
from OCP.gp import gp_Pnt,gp_Dir,gp_Ax1,gp_Ax2,gp_Trsf,gp_Vec
HERE=Path(__file__).resolve().parent
PIN="b767d53a4d345d3e64dced95eb1b0da2bf4ec17b"
SOURCES={
"shell":("raup_skal","f05da091c37669dded4b3b6cf4dbc6fc546643c8"),
"chassis":("raup_botn_chassis","4913e18282823bc54efeab4296f1e3eac7df9fd6"),
"ballast":("raup_ballast","e13251948324d0c05ac1eb8ac7756ee4cc8f0538"),
"cell":("raup_batteri_21700","6fec7cc76ca48af5346aa12ac06e4060ef315464"),
"pcb":("raup_drivar_pcb","b2a9d9616a5ebc6fb3b8b4e4bb3082cfa1331b2d"),
"led":("raup_led_berar","761c40230cce0689ce979757d6ca912667d322ee"),
"diffuser":("raup_diffusor","90c9d93ac6bc9cd67954f4bdb2f050a5eca08026"),
"clip":("raup_filmklips","589a678e53b2459300a3ef186b9a83f96bcb9cbf")}
FEET=[(-44,-52),(34,-2),(28,60),(-52,18)]
HOLES=[(-31.111111111111,31.111111111111),(13.333333333333,40)]
EPS=1e-5
def blob(p):
    b=p.read_bytes(); return hashlib.sha1(("blob "+str(len(b))+"\0").encode()+b).hexdigest()
def load(p):
    r=STEPControl_Reader()
    if r.ReadFile(str(p))!=IFSelect_RetDone: raise RuntimeError("STEP read failed "+str(p))
    r.TransferRoots()
    s=r.OneShape()
    if s.IsNull(): raise RuntimeError("null shape "+str(p))
    return s
def count(s):
    if s.IsNull():return 0
    e=TopExp_Explorer(s,TopAbs_SOLID); n=0
    while e.More():n+=1;e.Next()
    return n
def props(s):
    if s.IsNull() or count(s)==0:return 0.,None
    p=GProp_GProps()
    BRepGProp.VolumeProperties_s(s,p,EPS,True)
    c=p.CentreOfMass()
    return float(p.Mass()),[c.X(),c.Y(),c.Z()]
def bbox(s):
    b=Bnd_Box(); BRepBndLib.AddOptimal_s(s,b,False,False)
    return list(b.Get())
def cyl(x,y,z,r,h):
    return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x,y,z),gp_Dir(0,0,1)),r,h).Shape()
def rot(s,angle):
    tr=gp_Trsf();tr.SetRotation(gp_Ax1(gp_Pnt(0,0,0),gp_Dir(0,0,1)),math.radians(angle))
    return BRepBuilderAPI_Transform(s,tr,True).Shape()
def solid_poly(points,z,height):
    w=BRepBuilderAPI_MakePolygon()
    for x,y in points:w.Add(gp_Pnt(x,y,z))
    w.Close()
    if not w.IsDone():raise RuntimeError("polygon")
    f=BRepBuilderAPI_MakeFace(w.Wire()).Face()
    return BRepPrimAPI_MakePrism(f,gp_Vec(0,0,height)).Shape()
def cut(a,b):
    op=BRepAlgoAPI_Cut(a,b)
    if not op.IsDone():raise RuntimeError("cut failed")
    s=op.Shape()
    if s.IsNull():raise RuntimeError("null cut")
    return s
def ballast_candidate():
    data=json.loads((HERE/"BALLAST_KUTTBANAR_R03.json").read_text(encoding="utf-8"))
    s=solid_poly(data["outer"],3.8,5)
    for rect in data["rectangles"]:s=cut(s,solid_poly(rect,3.8,5))
    for x,y,r in data["holes_x_y_r"]:s=cut(s,cyl(x,y,3.8,r,5))
    if count(s)!=1 or not BRepCheck_Analyzer(s).IsValid():raise RuntimeError("invalid R03 solid")
    v,_=props(s)
    if abs(v-data["area_mm2"]*5)>.02:raise RuntimeError("R03 volume mismatch")
    p=HERE/"H200_ballast_R04_KANDIDAT.step"
    writer=STEPControl_Writer(); writer.Transfer(s,STEPControl_AsIs)
    if writer.Write(str(p))!=IFSelect_RetDone:raise RuntimeError("STEP export")
    new=load(p)
    if not BRepCheck_Analyzer(new).IsValid() or abs(props(new)[0]-v)>.02:raise RuntimeError("roundtrip")
    return {"volume_mm3":v,"bbox":bbox(new),"valid":True,"solid_count":count(new),"step_blob":blob(p)}
def load_named(name):
    if name in SOURCES:
        n,sha=SOURCES[name];p=HERE/(n+".step")
        if blob(p)!=sha:raise RuntimeError("source hash mismatch "+name)
        return load(p)
    if name=="ballast_R04":return load(HERE/"H200_ballast_R04_KANDIDAT.step")
    if name.startswith("foot") or name.startswith("seat"):
        i=int(name[-1])-1;x,y=FEET[i]
        # Feet as solid envelopes z=-2.2..0; seats are thin positive slabs for contact coverage.
        return cyl(x,y,0 if name.startswith("seat") else -2.2,3.95,.05 if name.startswith("seat") else 2.2)
    if name=="qr_cell":
        s=load_named("cell");b=bbox(rot(s,-22))
        x=(b[0]+b[3])/2;y=(b[1]+b[4])/2;z=(b[2]+b[5])/2
        q=BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x-69.4/2,y,z),gp_Dir(1,0,0)),18.9/2,69.4).Shape()
        return rot(q,22)
    if name=="adafruit":
        s=load_named("pcb");b=bbox(rot(s,-76));x=(b[0]+b[3])/2;y=(b[1]+b[4])/2
        return rot(BRepPrimAPI_MakeBox(gp_Pnt(x-38.1/2,y-33.02/2,b[2]),38.1,33.02,1.6).Shape(),76)
    if name.startswith(("shaft","head","nut","washer")):
        i=int(name[-1])-1;x,y=HOLES[i]
        # Diagnostic envelopes, NOT an approved screw/fastener stack.
        if name.startswith("shaft"):return cyl(x,y,1.3,1.5,7.5)
        if name.startswith("head"):return cyl(x,y,0,3.0,1.3)
        if name.startswith("washer"):return cyl(x,y,8.8,3.5,.5)
        if name.startswith("nut"):return cyl(x,y,9.3,3.2,2.4)
    raise KeyError(name)
def shape_stats(name):
    s=load_named(name); valid=BRepCheck_Analyzer(s).IsValid();v,c=props(s)
    return {"name":name,"valid":valid,"solid_count":count(s),"volume_mm3":v,"center_mm":c,"bbox_mm":bbox(s)}
def pair(a,b):
    A=load_named(a);B=load_named(b)
    if not (BRepCheck_Analyzer(A).IsValid() and BRepCheck_Analyzer(B).IsValid()):
        return {"a":a,"b":b,"status":"INVALID_INPUT"}
    ba=bbox(A);bb=bbox(B)
    if any(ba[i+3]<bb[i]-1e-6 or bb[i+3]<ba[i]-1e-6 for i in range(3)):
        return {"a":a,"b":b,"status":"DISJOINT_BBOX","overlap_mm3":0.0}
    op=BRepAlgoAPI_Common(A,B)
    if not op.IsDone():return {"a":a,"b":b,"status":"BOOLEAN_FAILED"}
    s=op.Shape()
    if not s.IsNull() and count(s)>0 and not BRepCheck_Analyzer(s).IsValid():
        return {"a":a,"b":b,"status":"INVALID_COMMON"}
    v,_=props(s)
    if v<-.001:return {"a":a,"b":b,"status":"NEGATIVE_VOLUME","overlap_mm3":v}
    return {"a":a,"b":b,"status":"OVERLAP" if v>.01 else "NO_VOLUME_ABOVE_0.01","overlap_mm3":max(0.,v)}
def worker(args,timeout=55):
    try:
        p=subprocess.run([sys.executable,"-u",str(Path(__file__).resolve()),*args],capture_output=True,text=True,timeout=timeout)
        if p.returncode!=0:return {"args":args,"status":"ERROR","detail":(p.stderr+"\n"+p.stdout)[-1500:]}
        lines=[l for l in p.stdout.splitlines() if l.startswith("JSON:")]
        if not lines:return {"args":args,"status":"NO_RESULT","detail":p.stdout[-500:]}
        return json.loads(lines[-1][5:])
    except subprocess.TimeoutExpired:return {"args":args,"status":"TIMEOUT"}
def save(data):
    (HERE/"R04_RESULTAT.json").write_text(json.dumps(data,indent=2,ensure_ascii=True),encoding="utf-8")
def main():
    data={"source_commit":PIN,"method":"OCP B-rep adaptive volume eps=1e-5; 0.01 mm3 reporting threshold, not tolerance/physical clearance","threshold_mm3":.01,"parts":[],"historical_pairs":[],"candidate_pairs":[],"envelope_pairs":[]}
    data["ballast_candidate"]=worker(["build"],180); print("BUILD",json.dumps(data["ballast_candidate"]),flush=True);save(data)
    for n in SOURCES:
        row=worker(["shape",n],60);data["parts"].append(row);print("PART",json.dumps(row),flush=True);save(data)
    for a,b in itertools.combinations(SOURCES,2):
        row=worker(["pair",a,b]);data["historical_pairs"].append(row);print("PAIR",json.dumps(row),flush=True);save(data)
    if data["ballast_candidate"].get("valid"):
        for b in SOURCES:
            row=worker(["pair","ballast_R04",b],90);data["candidate_pairs"].append(row);print("CANDIDATE",json.dumps(row),flush=True);save(data)
    for a,bs in [("qr_cell",["shell","chassis","ballast","pcb","led","diffuser","clip"]),("adafruit",["shell","chassis","ballast","cell","led","diffuser","clip"])]:
        for b in bs:
            row=worker(["pair",a,b]);data["envelope_pairs"].append(row);print("ENV",json.dumps(row),flush=True);save(data)
    for i in range(1,5):
        for a,b in [(f"seat{i}","chassis"),(f"foot{i}","chassis"),(f"foot{i}","shell")]:
            row=worker(["pair",a,b]);data["envelope_pairs"].append(row);print("ENV",json.dumps(row),flush=True);save(data)
    for i in range(1,3):
        for typ,bs in [("shaft",["chassis","ballast"]),("head",["chassis"]),("washer",["chassis","cell","pcb","led","clip"]),("nut",["chassis","cell","pcb","led","clip"])]:
            for b in bs:
                row=worker(["pair",typ+str(i),b]);data["envelope_pairs"].append(row);print("ENV",json.dumps(row),flush=True);save(data)
    data["completed"]=True;save(data);print("COMPLETE",flush=True)
if __name__=="__main__":
    if len(sys.argv)>1:
        cmd=sys.argv[1];result=ballast_candidate() if cmd=="build" else shape_stats(sys.argv[2]) if cmd=="shape" else pair(sys.argv[2],sys.argv[3])
        print("JSON:"+json.dumps(result,ensure_ascii=True),flush=True)
    else:main()

