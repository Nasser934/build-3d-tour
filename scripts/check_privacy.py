"""Check Git ignore behaviour in a disposable repository without reading any input plans."""
from pathlib import Path
import subprocess, tempfile
root = Path(__file__).resolve().parents[1]
private = """.env .env.local .env.example .ENV.PROD tls.pem a.key a.p12 private.PFX id_rsa id_ed25519 credentials1.json a.secret.json a.pdf floor.dwg a.dxf a.ifc a.skp a.blend project.json house-final/project.json house-final/tour.html house-final/scene.glb delivery-01/dist/plan.json house-final/dist/plan.json house-final/dist/p0.jpg house-final/dist/scene.dat house-final/studio/pr000.jpg audit-01/measurements.json audit-01/dist/plan.json input/plan.PDF site.CAD.DWG mycert.crt mycert.cer private.ppk input/house.jpg archive.DxF x/office.pdf x/examples/office/project.json custom/studio/model.py custom/dist/index.html custom/plan.json personal.kdbx private/a.txt""".split()
public = 'examples/office/office.pdf examples/office/project.json assets/example.json assets/kit/dist/index.html assets/kit/studio/model.py docs/build-3d-tour.zip docs/day.jpg scripts/build.py'.split()
with tempfile.TemporaryDirectory() as folder:
    tmp = Path(folder)
    (tmp/'.gitignore').write_bytes((root/'.gitignore').read_bytes())
    subprocess.run(['git','init','-q'],cwd=tmp,check=True)
    result = subprocess.run(['git','check-ignore','--no-index','--stdin'],cwd=tmp,
        input='\n'.join(private+public)+'\n',capture_output=True,text=True,check=True)
    ignored = set(result.stdout.splitlines())
    if ignored != set(private):
        raise SystemExit(f'Unexpected ignore results: {sorted(ignored ^ set(private))}')
    print(f'Passed {len(private)} private and {len(public)} public paths')
