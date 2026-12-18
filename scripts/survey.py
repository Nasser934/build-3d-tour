"""Survey supplied sheets locally. Emit evidence for the agent to interpret before modelling."""
from pathlib import Path
import argparse,hashlib,json,math,collections
def main():
 a=argparse.ArgumentParser()
 a.add_argument('out',type=Path)
 a.add_argument('files',nargs='+',type=Path)
 args=a.parse_args()
 args.out.mkdir(parents=True,exist_ok=False)
 (args.out / ".gitignore").write_text("*\n", encoding="utf8")
 report=[]
 for index,path in enumerate(args.files):
  k=path.suffix.lower();prefix='%03d'%index
  with path.open('rb') as f:
   digest=hashlib.sha256()
   for block in iter(lambda:f.read(1024*1024),b''):digest.update(block)
  record=dict(name=path.name,bytes=path.stat().st_size,sha256=digest.hexdigest())
  report.append(record)
  try:
   if k=='.pdf':
    import fitz
    doc=fitz.open(path);record['pages']=[]
    for i,p in enumerate(doc):
     s=min(3,2400/max(p.rect.width,p.rect.height))
     fn=prefix+'-%03d'%(i+1)
     p.get_pixmap(matrix=fitz.Matrix(s,s),alpha=False).save(str(args.out/(fn+'.png')))
     words=p.get_text('words')
     (args.out/(fn+'.json')).write_text(json.dumps(words,ensure_ascii=False),'utf8')
     record['pages'].append(dict(page=i+1,stem=fn,points=list(p.rect),rotation=p.rotation,pixels_per_point=s,words=len(words),paths=len(p.get_drawings()),inspect_scan=len(words)<5))
   elif k=='.dxf':
    import ezdxf
    d=ezdxf.readfile(path);m=d.modelspace()
    record.update(units_code=d.header.get('$INSUNITS',0),layers=collections.Counter(o.dxf.layer for o in m),entities=collections.Counter(o.dxftype() for o in m))
    with (args.out/(prefix+'.jsonl')).open('w',encoding='utf8') as target:
     for ent in m:
      row={'type':ent.dxftype(),'attribs':ent.dxfattribs()}
      if ent.dxftype()=='LWPOLYLINE':row['points']=list(ent.get_points('xyb'))
      if ent.dxftype()=='DIMENSION':
       try:row['measured']=ent.get_measurement()
       except Exception:pass
      target.write(json.dumps(row,default=str,ensure_ascii=False)+'\n')
   elif k in ('.png','.jpg','.jpeg','.webp','.tiff','.bmp'):
    from PIL import Image
    with Image.open(path) as im:record.update(pixels=list(im.size),orientation=im.getexif().get(274,1))
    with Image.open(path) as im:im.verify()
   else:record.update(manual='Review with a suitable local parser or request a neutral export.')
  except Exception as exc:record['error']=str(exc)
 (args.out/'sources.json').write_text(json.dumps(report,indent=2,ensure_ascii=False),'utf8')
 print('Source inventory',args.out/'sources.json')
 if any('error' in x for x in report):raise SystemExit('Some inputs need attention. Read sources.json')
if __name__=='__main__':main()
