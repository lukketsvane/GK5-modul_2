"""Test raised battery position as a geometry candidate only."""
from pathlib import Path
import json,math,itertools
from OCP.TopAbs import TopAbs_SOLID
from OCP.TopExp import TopExp_Explorer
from OCP.TopoDS import TopoDS
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCylinder
from OCP.gp import gp_Trsf,gp_Vec,gp_Ax2,gp_Pnt,gp_Dir
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
import kontroller_samanstilling as k
P=Path(__file__).parent/"R04_BATTERI_ALTERNATIV.json"
ex=TopExp_Explorer(k.load(Path(__file__).parent/"raup_assembly.step"),TopAbs_SOLID)
placed={}
for n in ["shell","chassis","ballast","cell","pcb","led","clip","diffuser"]:
    assert ex.More()
    placed[n]=TopoDS.Solid_s(ex.Current());ex.Next()
assert not ex.More()
b=k.bbox(k.rot(placed["cell"],-22));x=(b[0]+b[3])/2;y=(b[1]+b[4])/2;z=(b[2]+b[5])/2
def common(a,b):
    ba=k.bbox(a);bb=k.bbox(b)
    if any(ba[i+3]<bb[i]-1e-6 or bb[i+3]<ba[i]-1e-6 for i in range(3)):return 0.
    op=BRepAlgoAPI_Common(a,b)
    if not op.IsDone():raise RuntimeError("boolean")
    return k.props(op.Shape())[0]
def dist(a,b):
    d=BRepExtrema_DistShapeShape(a,b);d.Perform()
    return d.Value() if d.IsDone() else None
def cell(L,dx,dy,dz):
    return k.rot(BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x+dx-L/2,y+dy,z+dz),gp_Dir(1,0,0)),9.45,L).Shape(),22)
shaft=k.cyl(*k.HOLES[0],1.3,1.5,11.4)
rows=[]
# Scan a small, explicitly limited grid in the local cell coordinate system.
for dx,dy,dz in [(0,0,1.0),(0,0,1.5),(0,-.5,1.0),(0,-1,1.5),(-.5,-.5,1.5),(.5,-.5,1.5),(0,0,2.0)]:
    q=cell(73.4,dx,dy,dz)
    others={"shell":placed["shell"],"chassis":placed["chassis"],"pcb":placed["pcb"],"led":placed["led"],"clip":placed["clip"],"diffuser":placed["diffuser"],"shaft1":shaft}
    overlap={n:common(q,s) for n,s in others.items()}
    row={"local_shift_xyz_mm":[dx,dy,dz],"contact_envelope_length_mm":73.4,"diameter_mm":18.9,"overlap_mm3":overlap}
    if max(overlap.values())<=.01:
        row["minimum_distance_mm"]={n:dist(q,s) for n,s in others.items()}
    rows.append(row);P.write_text(json.dumps({"status":"diagnostic; no cradle redesign, contact selection or physical approval","rows":rows},indent=2))
    print(json.dumps(row),flush=True)

