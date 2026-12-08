"""Raised dummy-contact envelope and removable positioning coupon. No live cell."""
from pathlib import Path
import math,json
from OCP.TopAbs import TopAbs_SOLID
from OCP.TopExp import TopExp_Explorer
from OCP.TopoDS import TopoDS,TopoDS_Compound
from OCP.BRep import BRep_Builder
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCylinder,BRepPrimAPI_MakeBox
from OCP.gp import gp_Pnt,gp_Dir,gp_Ax2
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common,BRepAlgoAPI_Cut
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs
from OCP.IFSelect import IFSelect_RetDone
import kontroller_samanstilling as k
HERE=Path(__file__).parent
ex=TopExp_Explorer(k.load(HERE/"raup_assembly.step"),TopAbs_SOLID);names=["shell","chassis","ballast","cell","pcb","led","clip","diffuser"];P={}
for n in names:P[n]=TopoDS.Solid_s(ex.Current());ex.Next()
assert not ex.More()
b=k.bbox(k.rot(P["cell"],-22));x=(b[0]+b[3])/2;y=(b[1]+b[4])/2;z=(b[2]+b[5])/2
dx,dy,dz=.5,-.5,1.5
def env(L,r):return k.rot(BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x+dx-L/2,y+dy,z+dz),gp_Dir(1,0,0)),r,L).Shape(),22)
q=env(73.4,9.45);ballast=k.load_named("ballast_R04")
feet=[k.load_named("foot"+str(i)) for i in range(1,5)]
def compound(parts):
    b=BRep_Builder();s=TopoDS_Compound();b.MakeCompound(s)
    for p in parts:b.Add(s,p)
    return s
def export_step(s,n,N):
    p=HERE/n;w=STEPControl_Writer();w.Transfer(s,STEPControl_AsIs)
    assert w.Write(str(p))==IFSelect_RetDone
    r=k.load(p);assert k.count(r)==N and BRepCheck_Analyzer(r).IsValid()
    return {"name":n,"solids":N,"blob":k.blob(p)}
def export_stl(s,n):
    p=HERE/n;BRepMesh_IncrementalMesh(s,.025,False,.08,True);w=StlAPI_Writer();w.ASCIIMode=False
    assert w.Write(s,str(p))
    return {"name":n,"blob":k.blob(p)}
report={"status":"diagnostic, dry mockup only, not electrically approved","shift_local_xyz_mm":[dx,dy,dz],"envelope_mm":[73.4,18.9,18.9],"exports":[]}
assembly=compound([P["shell"],P["chassis"],ballast,q,P["pcb"],P["led"],P["clip"],P["diffuser"],*feet])
report["exports"].append(export_step(assembly,"H200_R04_KONTAKTROM_KANDIDAT.step",12))
# Standalone full contact length dummy oriented on global X, easy to reorient for print.
dummy=BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(0,0,0),gp_Dir(0,0,1)),9.45,73.4).Shape()
report["exports"].append(export_stl(dummy,"H200_R04_KONTAKTROM_DUMMY_73_4.stl"))
# A trial shim uses the as-exported cradle as its mating surface. It is intentionally
# a removable fit-check aid, not a designed battery holder, and has no retention.
try:
    box=k.rot(BRepPrimAPI_MakeBox(gp_Pnt(x-7.5,y-4.8,12.2),15,9.6,4.1).Shape(),22)
    shim=k.cut(k.cut(box,P["chassis"]),env(78,9.6))
    valid=k.count(shim)==1 and BRepCheck_Analyzer(shim).IsValid()
    v=k.props(shim)[0]
    overlaps={}
    for n,s in [(n,P[n]) for n in ["shell","chassis","pcb","led","clip","diffuser"]]+[("ballast",ballast),("dummy",q)]:
        op=BRepAlgoAPI_Common(shim,s)
        if not op.IsDone():raise RuntimeError("shim common")
        overlaps[n]=k.props(op.Shape())[0]
    report["shim"]={"valid":valid,"volume_mm3":v,"overlap_mm3":overlaps,"status":"geometry only; removable trial, no retention or material approval"}
    if valid and v>1 and max(overlaps.values())<=.01:
        report["exports"].append(export_step(shim,"H200_R04_SHIM_PROVEEMNE.step",1))
        report["exports"].append(export_stl(shim,"H200_R04_SHIM_PROVEEMNE.stl"))
    else:report["shim"]["status"]="REJECTED, no export"
except Exception as e:report["shim"]={"status":"REJECTED","error":repr(e)}
(HERE/"R04_KONTAKTROM_RESULTAT.json").write_text(json.dumps(report,indent=2))
print(json.dumps(report),flush=True)

