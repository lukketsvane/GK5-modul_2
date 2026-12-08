"""Rebuild R03 candidate from checked 2D cut paths. No production release."""
from pathlib import Path
import math,json
import cadquery as cq
import ezdxf
import trimesh
from shapely.geometry import Polygon, Point
HERE=Path(__file__).resolve().parent
J=json.loads((HERE/"BALLAST_KUTTBANAR_R03.json").read_text())
OUT=HERE/"ut_kandidat"
OUT.mkdir(exist_ok=True)
outer=J["outer"]; rect=J["rectangles"]; holes=J["holes_x_y_r"]
p=Polygon(outer)
assert p.is_valid and len(outer)==670
for r in rect:
    q=Polygon(r); assert p.contains(q); p=p.difference(q)
for x,y,r in holes:
    q=Point(x,y).buffer(r,quad_segs=512); assert p.contains(q); p=p.difference(q)
assert abs(p.area-J["area_mm2"])<.001
def wire(points): return cq.Wire.makePolygon([cq.Vector(x,y,3.8) for x,y in points],close=True)
solid=cq.Solid.extrudeLinear(wire(outer),[],cq.Vector(0,0,5))
for r in rect: solid=solid.cut(cq.Solid.extrudeLinear(wire(r),[],cq.Vector(0,0,5)))
for x,y,r in holes: solid=solid.cut(cq.Solid.makeCylinder(r,5,cq.Vector(x,y,3.8)))
assert solid.isValid() and len(solid.Solids())==1
assert abs(solid.Volume()-p.area*5)<.02
base=OUT/"H200_ballast_R03_KANDIDAT"
cq.exporters.export(solid,str(base.with_suffix(".step")))
cq.exporters.export(solid,str(base.with_suffix(".stl")),tolerance=.02,angularTolerance=.05)
s2=cq.importers.importStep(str(base.with_suffix(".step"))).val()
assert s2.isValid() and abs(s2.Volume()-solid.Volume())<.01
mesh=trimesh.load_mesh(base.with_suffix(".stl"))
assert mesh.is_watertight and len(mesh.split())==1 and mesh.volume>0
doc=ezdxf.new("R2010"); doc.units=4; doc.layers.new("KUTT_1_1"); doc.layers.new("REFERANSE")
m=doc.modelspace()
for poly in [outer,*rect]: m.add_lwpolyline(poly,close=True,dxfattribs={"layer":"KUTT_1_1"})
for x,y,r in holes: m.add_circle((x,y),r,dxfattribs={"layer":"KUTT_1_1"})
m.add_line((-50,-75),(50,-75),dxfattribs={"layer":"REFERANSE"})
m.add_text("R03 H200 KANDIDAT | S235 5 MM | 2 x D3.4 | 2 UTSPARINGAR | REF 100 MM | IKKJE FRIGJEVEN",dxfattribs={"layer":"REFERANSE","height":2.5}).set_placement((-65,-82))
doc.saveas(base.with_suffix(".dxf"))
r=ezdxf.readfile(base.with_suffix(".dxf"))
cut=[e for e in r.modelspace() if e.dxf.layer=="KUTT_1_1"]
assert len(cut)==5 and sum(e.dxftype()=="CIRCLE" for e in cut)==2
print("R03 digital candidate",solid.Volume(),"mm3; not physically validated")
