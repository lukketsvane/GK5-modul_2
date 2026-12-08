"""Read immutable Git blobs, independent of autocrlf; do not modify working tree."""
import pathlib, subprocess, tempfile, sys
HERE=pathlib.Path(__file__).resolve().parent
REPO=pathlib.Path(subprocess.check_output(["git","-C",str(HERE),"rev-parse","--show-toplevel"],text=True).strip())
ROOT="Leveranse/konsept C - raup/"
BASE="b767d53a4d345d3e64dced95eb1b0da2bf4ec17b"
R02="ff95c004532d249f0100427faaaa567f553203e6"
CAD=["raup_batteri_21700.step","raup_drivar_pcb.step","raup_diffusor_flat.step","raup_ballast.step","raup_botn_chassis.step"]
PROD=["raup_ballast_1til1.dxf","raup_diffusor_1til1.dxf","raup_batteri_21700.stl","raup_drivar_pcb.stl","raup_led_berar.stl","raup_diffusor_flat_P1S.stl","raup_diffusor.stl","raup_ballast.stl"]
AUDIT=["kontroller_cad.py","kontroller_step_dxf.py","CAD_MALING.json","CAD_ENTITETAR_R02.json"]
def main():
    with tempfile.TemporaryDirectory(prefix="raup-audit-") as tmp:
        tmp=pathlib.Path(tmp)
        for ref,folder,names in [(BASE,"cad",CAD),(BASE,"produksjon",PROD),(R02,"AHO_WORKS_R02",AUDIT)]:
            (tmp/folder).mkdir()
            for name in names:
                data=subprocess.check_output(["git","-C",str(REPO),"cat-file","blob",ref+":"+ROOT+folder+"/"+name])
                (tmp/folder/name).write_bytes(data)
        for n in AUDIT[:2]:
            subprocess.run([sys.executable,str(tmp/"AHO_WORKS_R02"/n)],check=True)
    return 0
if __name__=="__main__": raise SystemExit(main())
