"""Run regressions independently of a client project."""
from pathlib import Path
import json,sys,subprocess,tempfile
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as d:
 for case,expect in [('valid',None),('furniture','blocked'),('width','Source dimensions disagree'),('hinge','Specify hinge'),('swing','clash')]:
  model=json.loads((root/'assets/example.json').read_text('utf8'))
  floor=model['levels'][0]
  if case=='furniture':floor['items'].append(['box',2.4,.26,0,.5,.25,1,'998877',1,True])
  if case=='swing':floor['items'].append(['box',2.18,.92,0,.1,.1,1,'998877',1,True])
  if case=='width':floor['rooms'][0]['size'][0]+=0.25
  if case=='hinge':floor['walls'][0][4][0][3]=0
  fn=Path(d)/'model.json'
  fn.write_text(json.dumps(model),'utf8')
  res=subprocess.run([sys.executable,root/'scripts/build.py',fn,Path(d)/case,'--quality','check'],capture_output=True,text=True)
  if (expect is None and res.returncode!=0) or (expect and (res.returncode==0 or expect not in res.stdout+res.stderr)):
   raise RuntimeError(case+' gave unexpected result\n'+res.stdout+res.stderr)
  print('Pass',case,flush=True)
