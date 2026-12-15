"""Build one language or all four editions from a single evidence set."""
import sys, subprocess as sp, shutil, concurrent.futures
from pathlib import Path
from PIL import Image, ImageOps

here=Path(__file__).resolve().parent
g=here/'generated'
(g/'gray').mkdir(parents=True,exist_ok=True)
for f in (here/'src/figures').glob('*.png'):
    ImageOps.grayscale(Image.open(f)).save(g/'gray'/f.name)
for f in (here.parent/'assets').glob('*.svg'):
    sp.run(['inkscape',str(f),'--export-text-to-path','--export-filename='+str(g/(f.stem+'.pdf'))],check=True)

def build(pair):
    lang,bw=pair
    folder=here/('src' if lang=='FR' else 'reproduction')
    job=lang+('-BW' if bw else '-Color')
    cmd=['xelatex','-no-shell-escape','-halt-on-error','-interaction=nonstopmode','-jobname='+job,
         (r'\def\PrintEdition{1}' if bw else '')+r'\input{main.tex}']
    for _ in range(3):
        result=sp.run(cmd,cwd=folder,stdout=sp.PIPE,stderr=sp.STDOUT)
        if result.returncode: raise RuntimeError(result.stdout[-1800:].decode(errors='replace'))
        if b'Rerun' not in result.stdout and b'undefined' not in result.stdout and _>0: break
    out=here/('M352-M354-'+job+'.pdf')
    shutil.move(str(folder/(job+'.pdf')),out)
    print(out.name,flush=True)

if __name__=='__main__':
    langs=sys.argv[1:] or ['FR','EN']
    if any(x not in ('FR','EN') for x in langs): raise SystemExit('Choose FR or EN')
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(build,[(lang,b) for lang in langs for b in (False,True)]))
