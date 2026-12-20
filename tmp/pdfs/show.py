import fitz,sys
from PIL import Image,ImageDraw,ImageChops
from pathlib import Path
q=Path('tmp/pdfs')
def sheet(file,pages,height,cols,output):
 d=fitz.open(file) if not Path(file).is_dir() else None
 ims=[]
 if not pages:pages=range(1,len(d)+1)
 for n in pages:
  if d:
   p=d[n-1];z=height/p.rect.height;pix=p.get_pixmap(matrix=fitz.Matrix(z,z))
   im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
  else:
   im=Image.open(Path(file)/f'{n:03}.png').convert('RGB');im.thumbnail((height,height))
  ims.append(im)
 w=max(im.width for im in ims)+3;h=max(im.height for im in ims)+3
 s=Image.new('RGB',(w*cols,h*((len(ims)+cols-1)//cols)),'#bec4c9')
 for i,im in enumerate(ims):
  x=i%cols*w;y=i//cols*h;s.paste(im,(x,y))
  ImageDraw.Draw(s).text((x+3,y+3),str(pages[i]),fill='red')
 s.save(q/output)
if __name__=='__main__':sheet(sys.argv[1],list(map(int,sys.argv[4:])),int(sys.argv[2]),int(sys.argv[3]),'show.png')
