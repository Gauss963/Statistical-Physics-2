from config import *
from PIL import Image
import hashlib
for id,file in [('new','main.pdf'),('old','Statistical-Physics-2.pdf')]:
 d=fitz.open(file)
 print(id,file,len(d),hashlib.sha256(Path(file).read_bytes()).hexdigest(),flush=True)
 assert len(list(Path('proof',id).glob('*.png')))==len(d)
 for i,p in enumerate(d,1):
  s=1400/p.rect.height
  a=p.get_pixmap(matrix=fitz.Matrix(s,s),colorspace=fitz.csGRAY if id=='old' else fitz.csRGB)
  with Image.open(Path('proof',id,f'{i:03}.png')) as im:
   assert (a.width,a.height)==im.size and im.tobytes()==a.samples,(id,i)
 print('verified',len(d),flush=True)
