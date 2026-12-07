"""Attførbar, straumlaus digital kontroll. Python 3, utan eksterne bibliotek.
Køyr frå kva mappe som helst: python AHO_WORKS_R02/kontroller_cad.py
Skriv berre til stdout; originalane blir ikkje endra.
"""
import hashlib
import json
import math
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / "produksjon"
BASE = json.loads((HERE / "CAD_MALING.json").read_text(encoding="utf-8"))

def blob_sha(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()

def stl_bounds(data, angle):
    n, = struct.unpack_from("<I", data, 80)
    if len(data) != 84 + 50 * n:
        raise ValueError("STL er ikkje forventa binærformat")
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    lows = [[math.inf]*3 for _ in range(2)]
    highs = [[-math.inf]*3 for _ in range(2)]
    for i in range(n):
        for j in range(3):
            x, y, z = struct.unpack_from("<fff", data, 84 + 50*i + 12 + 12*j)
            for k, v in enumerate(((x,y,z), (c*x+s*y,-s*x+c*y,z))):
                for q, a in enumerate(v):
                    lows[k][q] = min(lows[k][q], a)
                    highs[k][q] = max(highs[k][q], a)
    return n, *[[round(hi-lo,3) for lo,hi in zip(l,h)] for l,h in zip(lows,highs)]

def dxf_bounds(data):
    lines = data.decode("utf-8-sig").splitlines()
    entities = []
    for code,value in zip(lines[::2], lines[1::2]):
        code,value = code.strip(),value.strip()
        if code == "0":
            entities.append([value,[]])
        elif entities:
            entities[-1][1].append((code,value))
    polys = [p for t,p in entities if t=="LWPOLYLINE" and ("8","KUTT_1_1") in p]
    if len(polys)!=1:
        raise ValueError("Venta éin KUTT_1_1-polyline")
    xs = [float(v) for k,v in polys[0] if k=="10"]
    ys = [float(v) for k,v in polys[0] if k=="20"]
    return len(xs), [round(max(xs)-min(xs),3),round(max(ys)-min(ys),3)]

def close(a,b):
    return len(a)==len(b) and all(abs(x-y)<=0.002 for x,y in zip(a,b))

def main():
    results = []
    for row in BASE["stl"]:
        data = (ROOT / row["file"]).read_bytes()
        n,g,l = stl_bounds(data,row["angle"])
        sha = blob_sha(data)
        ok = sha==row["blob"] and n==row["triangles"] and close(g,row["global"]) and close(l,row["local"])
        results.append({"file":row["file"],"blob":sha,"triangles":n,"global":g,"local":l,"same_as_R01":ok})
    row = BASE["dxf"]
    data = (ROOT / row["file"]).read_bytes()
    n, size = dxf_bounds(data)
    sha = blob_sha(data)
    results.append({"file":row["file"],"blob":sha,"vertices":n,"size":size,"same_as_R01":sha==row["blob"] and n==row["vertices"] and close(size,row["size"])})
    print(json.dumps(results,ensure_ascii=False,indent=2))
    return 0 if all(r["same_as_R01"] for r in results) else 1

if __name__=="__main__":
    raise SystemExit(main())
