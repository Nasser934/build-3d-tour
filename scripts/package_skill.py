"""Package only reviewed skill resources. Keep generated client data out of the ZIP."""
import ast,hashlib,subprocess,zipfile
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def package():
    portable=root/'portable/PlanTour.py'
    text=portable.read_text('utf8')
    sources=ast.literal_eval(next(s.value for s in ast.parse(text).body if isinstance(s,ast.Assign) and s.targets[0].id=='FILES'))
    names=sorted(set(sources)|{'requirements.txt','requirements.in','SECURITY.md'})
    tracked=set(subprocess.check_output(['git','ls-files','-z'],cwd=root).decode().strip(chr(0)).split(chr(0)))
    def read(name):
        p=root/name
        if name not in tracked or p.is_symlink() or not p.resolve().is_relative_to(root):
            raise ValueError(name)
        return p.read_bytes()
    code=text.split('FILES = {',1)[0]+'FILES = {\n'
    for name in names:
        code+=f'    {name!r}: (\n'+''.join('        '+repr(s)+'\n' for s in read(name).decode().splitlines(keepends=True))+'    ),\n'
    code+="}\nif __name__=='__main__':\n    main()\n"
    portable.write_bytes(code.encode())
    archive=root/'docs/build-3d-tour.zip'
    with zipfile.ZipFile(archive,'w') as z:
        for name in sorted(set(names)|{'agents/openai.yaml','assets/icon.svg','SKILL.md'}):
            item=zipfile.ZipInfo('build-3d-tour/'+name)
            item.external_attr=0o100644<<16
            z.writestr(item,read(name),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    with zipfile.ZipFile(archive) as z:
        for name in z.namelist():
            if z.read(name)!=read(name.split('/',1)[1]):raise ValueError(name)
    manifest=''.join(hashlib.sha256(read(n)).hexdigest()+'  '+n+'\n' for n in sorted(tracked-{'SHA256SUMS.txt'}))
    (root/'SHA256SUMS.txt').write_bytes(manifest.encode())
if __name__=='__main__':package()
