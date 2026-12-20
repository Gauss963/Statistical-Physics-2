from pathlib import Path
import json,fitz,subprocess
from PIL import Image
q=Path('tmp/pdfs')
doc=fitz.open("Statistical-Physics-2.pdf")
lines=[]
for i,p in enumerate(doc,1):
 f=f'proof/old/{i:03}.png'
 w,h=Image.open(f).size
 a,b=p.rect.width/w,p.rect.height/h
 t=q/f'layer/{i:03}.tsv'
 if not t.exists():
  out=subprocess.check_output(['tesseract',f,'stdout','-l','eng','tsv'],stderr=subprocess.DEVNULL)
  t.write_bytes(out)
 d={}
 for row in t.read_text().splitlines()[1:]:
  vals=row.split('\t',11)
  if len(vals)<12 or not vals[-1].strip():continue
  x,y,u,v=map(int,vals[6:10]);r=x+u;s=y+v;k=tuple(vals[1:5])
  l=d.setdefault(k,[x*a,y*b,r*a,s*b,''])
  l[:]=[min(l[0],x*a),min(l[1],y*b),max(l[2],r*a),max(l[3],s*b),(l[4]+' '+vals[-1]).strip()]
 lines.append(list(d.values()))
 t.with_suffix('.txt').write_text('\n'.join(l[-1] for l in lines[-1]))
 if i%10==0 or i==len(doc):
  print(i,flush=True)
  (q/'lines.json').write_text(json.dumps(lines,ensure_ascii=False))
