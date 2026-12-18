"""Build a project in a fresh output directory. Python 3.11+, numpy, scipy, Pillow, Node.js 20+."""
import argparse,sys,subprocess,shutil,os,json,base64,re
from pathlib import Path
def main(root=Path(__file__).resolve().parents[1]):
 ap=argparse.ArgumentParser()
 ap.add_argument('project',type=Path)
 ap.add_argument('output',type=Path)
 ap.add_argument('--quality',choices=['check','basic','draft','final'],default='draft')
 ap.add_argument('--language',default=None)
 ap.add_argument('--offline',action='store_true')
 a=ap.parse_args()
 p=json.loads(a.project.read_text("utf-8-sig"))
 if a.language:p['language']=a.language
 out=a.output.resolve()
 if out.exists() and any(out.iterdir()):ap.error('Choose a fresh output folder')
 shutil.copytree(root/'assets/kit',out,dirs_exist_ok=True,ignore=shutil.ignore_patterns('__pycache__','*.so','*.pyc'))
 (out / ".gitignore").write_text("*\n", encoding="utf8")
 (out/'project.json').write_text(json.dumps(p,ensure_ascii=False,indent=2),'utf8')
 dist=out/'dist';studio=out/'studio'
 env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','TOUR_LOD':'0','STEP':'.108' if a.quality=='final' else '.23','BASIC':str(int(a.quality=='basic'))}
 def run(*args,**kw):
  print('>',*args,flush=True)
  subprocess.run(args,cwd=studio,env={**env,**kw},check=True)
 py=sys.executable
 run(py,'model.py')
 for f in dist.glob('*.mjs'):run('node','--check',str(f))
 run('node','doorcheck.mjs');run('node','routes.mjs')
 if a.quality=='check':return
 run(py,'surfaces.py')
 if a.quality=='basic':run(py,'preview.py')
 else:
  run('g++','-shared','-fPIC','-O3','-ffast-math','-fopenmp','trace.cpp','-o','trace.so','-l:libembree4.so.4')
  for night in (False,True):
   run(py,'bake.py',*(['night'] if night else []),PANO='4096' if a.quality=='final' else '1024',RAYS=('144' if night else '192') if a.quality=='final' else '24')
 run(py,'export.py');run(py,'bounds.py');run(py,'glb.py')
 run(py,'preview.py',TOUR_LOD='1',STEP='.4')
 run('node','smoke.mjs')
 if a.offline:
  import mimetypes
  files={}
  for f in dist.iterdir():
   if f.suffix not in ('.mjs','.html'):
    files[f.name]='data:'+(mimetypes.guess_type(f.name)[0] or 'application/octet-stream')+';base64,'+base64.b64encode(f.read_bytes()).decode()
  js='const packed='+json.dumps(files)+';\n'
  for name in ['engine','flight','physics','tour']:
   js+=re.sub('^import .*?$','',(dist/(name+'.mjs')).read_text('utf8'),flags=re.M)+'\n'
  if '</script' in js.lower():raise ValueError('Unexpected script delimiter')
  html=(dist/'index.html').read_text('utf8').replace('<script type="module" src="tour.mjs"></script>','<script type="module">'+js+'</script>')
  (out/'tour.html').write_text(html,'utf8')
  subprocess.run(['node','--input-type=module','--check'],input=js,text=True,check=True)
 print('Ready',dist)
if __name__=='__main__':main()
