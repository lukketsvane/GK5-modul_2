from pathlib import Path
import json
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut,BRepAlgoAPI_Common
from OCP.BRepCheck import BRepCheck_Analyzer
from kontroller_samanstilling import load_named,count,props,bbox
a=load_named("ballast");b=load_named("ballast_R04")
out={}
for n,s in [("original",a),("R04",b)]:
    row={}
    for eps in [None,1e-3,1e-5,1e-7,1e-9]:
        p=GProp_GProps()
        if eps is None:BRepGProp.VolumeProperties_s(s,p,True)
        else:row["err_"+str(eps)]=BRepGProp.VolumeProperties_s(s,p,eps,True)
        row["v_"+str(eps)]=p.Mass()
    BRepMesh_IncrementalMesh(s,.015,False,.04,True)
    p=GProp_GProps();BRepGProp.VolumeProperties_s(s,p,True,False,True)
    row["v_triangulated"]=p.Mass()
    out[n]=row
    print(n,json.dumps(row),flush=True)
    Path("R04_VOLUME.json").write_text(json.dumps(out,indent=2))
# Keep the actual candidate comparison independent of the integration method.
for n,x,y in [("original_minus_R04",a,b),("R04_minus_original",b,a)]:
    op=BRepAlgoAPI_Cut(x,y)
    s=op.Shape()
    row={"done":op.IsDone(),"solids":count(s),"valid":BRepCheck_Analyzer(s).IsValid() if not s.IsNull() else None}
    if count(s)>0:row["adaptive_volume_mm3"]=props(s)[0]
    out[n]=row;print(n,json.dumps(row),flush=True);Path("R04_VOLUME.json").write_text(json.dumps(out,indent=2))

