"""Read-only STEP entity and DXF cut-layer audit. Python 3, no dependencies.
Run: python AHO_WORKS_R02/kontroller_step_dxf.py
from the Raup directory, or run by absolute path. Not a B-rep validator.
"""
from pathlib import Path
import math, re, json, hashlib

ROOT = Path(__file__).resolve().parent.parent

def source(rel):
    p = ROOT / rel
    data = p.read_bytes()
    # Git blob id, not raw SHA-1
    sha = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    return data.decode("utf-8-sig"), sha

def step(rel, angle=0):
    s, sha = source(rel)
    pts = {}
    for i, xyz in re.findall(r"#(\d+)\s*=\s*CARTESIAN_POINT\s*\([^,]*,\s*\(([^)]+)\)\s*\)", s):
        a = tuple(float(n) for n in xyz.split(","))
        if len(a) == 3:
            pts[i] = a
    vs = [pts[i] for i in re.findall(r"VERTEX_POINT\s*\([^,]*,\s*#(\d+)\s*\)", s) if i in pts]
    def spans(points):
        a = math.radians(angle)
        q = [(x*math.cos(a)+y*math.sin(a), -x*math.sin(a)+y*math.cos(a), z) for x,y,z in points]
        return [round(max(t)-min(t), 5) for t in zip(*q)]
    return {"blob":sha, "vertex_count":len(vs), "local_vertex_span_mm":spans(vs),
            "all_cartesian_control_point_span_mm_NOT_exact_BRep_bbox":spans(list(pts.values())),
            "cylinder_radii_mm":[float(x) for x in re.findall(r"CYLINDRICAL_SURFACE\s*\([^,]*,\s*#\d+,\s*([^)]+)\)", s)]}

def dxf(rel):
    s,sha=source(rel)
    a=s.splitlines()
    entities=[]
    for code,value in zip(a[::2],a[1::2]):
        code,value=code.strip(),value.strip()
        if code=="0":
            entities.append({"type":value})
        elif entities:
            entities[-1].setdefault(code,[]).append(value)
    cut=[e for e in entities if e.get("8")==["KUTT_1_1"]]
    xy=[(float(x),float(y)) for e in cut if e["type"]=="LWPOLYLINE" for x,y in zip(e.get("10",[]),e.get("20",[]))]
    circles=[float(e["40"][0])*2 for e in cut if e["type"]=="CIRCLE"]
    return {"blob":sha,"cut_vertices":len(xy),
            "cut_polyline_span_mm":[round(max(t)-min(t),5) for t in zip(*xy)],
            "cut_circle_diameters_mm":circles,
            "cut_circle_centres_xy_mm":[[float(e['10'][0]),float(e['20'][0])] for e in cut if e['type']=='CIRCLE']}

def main():
    out = {
        "battery_local":step("cad/raup_batteri_21700.step",22),
        "pcb_local":step("cad/raup_drivar_pcb.step",76),
        "pcb_global":step("cad/raup_drivar_pcb.step"),
        "flat_diffuser":step("cad/raup_diffusor_flat.step"),
        "ballast":step("cad/raup_ballast.step"),
        "chassis":step("cad/raup_botn_chassis.step"),
        "diffuser_dxf":dxf("produksjon/raup_diffusor_1til1.dxf"),
        "ballast_dxf":dxf("produksjon/raup_ballast_1til1.dxf"),
    }
    print(json.dumps(out,indent=2))
    # Assertions only for inspected geometry, no physical or B-rep claim.
    assert abs(out["battery_local"]["local_vertex_span_mm"][0]-65.2)<0.02
    assert 9.2 in out["battery_local"]["cylinder_radii_mm"]
    assert abs(out["pcb_local"]["local_vertex_span_mm"][0]-32.55)<0.02
    assert abs(out["pcb_local"]["local_vertex_span_mm"][2]-4.7)<0.02
    assert abs(out["flat_diffuser"]["local_vertex_span_mm"][2]-0.8)<0.001
    assert abs(out["ballast"]["local_vertex_span_mm"][2]-5.0)<0.001
    assert abs(out["diffuser_dxf"]["cut_polyline_span_mm"][1]-194)<0.01
    assert len(out["ballast_dxf"]["cut_circle_diameters_mm"])==2
    assert all(abs(d-3.4)<1e-6 for d in out['ballast_dxf']['cut_circle_diameters_mm'])
    assert out['ballast']['cylinder_radii_mm'].count(1.7)==2
    assert out['chassis']['cylinder_radii_mm'].count(1.7)==3
    assert out['chassis']['cylinder_radii_mm'].count(5.2)==1
    assert out['ballast_dxf']['cut_vertices']==2660
    # Pin the directly inspected file versions (not merely a geometric resemblance).
    baseline=json.loads((Path(__file__).parent/'CAD_ENTITETAR_R02.json').read_text(encoding='utf-8'))
    for key,source_key in [('battery_local','battery'),('pcb_local','pcb'),('flat_diffuser','flat'),('ballast','ballast'),('chassis','chassis')]:
        assert out[key]['blob']==baseline['step'][source_key]['blob']
    for key,source_key in [('ballast_dxf','ballast'),('diffuser_dxf','diffuser')]:
        assert out[key]['blob']==baseline['dxf'][source_key]['blob']
    print("Entity checks match GK5-01 findings; not physical verification.")

if __name__=="__main__":
    main()
