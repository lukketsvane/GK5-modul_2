import json
from pathlib import Path
from OCP.TopAbs import TopAbs_SOLID
from OCP.TopExp import TopExp_Explorer
from OCP.TopoDS import TopoDS
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
from kontroller_samanstilling import load,load_named,bbox,props,blob,count
from OCP.BRepBndLib import BRepBndLib
a=load(Path("raup_assembly.step"));ex=TopExp_Explorer(a,TopAbs_SOLID);solids=[]
while ex.More():
    s=TopoDS.Solid_s(ex.Current())
    solids.append({"bbox_mm":bbox(s),"valid":BRepCheck_Analyzer(s).IsValid()})
    ex.Next()
print("ASSEMBLY",json.dumps(solids),flush=True)
s=BRepAlgoAPI_Common(load_named("shell"),load_named("chassis")).Shape()
out={"source_assembly_blob":blob(Path("raup_assembly.step")),"solids":solids,"shell_chassis":{"valid":BRepCheck_Analyzer(s).IsValid(),"solids":count(s),"bbox_mm":bbox(s),"adaptive_volume_mm3":props(s)[0]}}
BRepMesh_IncrementalMesh(s,.015,False,.04,True)
p=GProp_GProps();BRepGProp.VolumeProperties_s(s,p,True,False,True);out["shell_chassis"]["triangulated_volume_mm3"]=p.Mass()
print("SHELL_CHASSIS",json.dumps(out["shell_chassis"]),flush=True)
Path("R04_ASSEMBLY.json").write_text(json.dumps(out,indent=2))

