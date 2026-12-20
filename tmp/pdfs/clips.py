from config import *
import sys
from PIL import Image, ImageDraw
d=fitz.open(source)
args=list(map(int,sys.argv[1:]))
ims=[]
for n,y,y2 in zip(*[iter(args)]*3):
 p=d[n-1];z=1450/p.rect.width
 pix=p.get_pixmap(clip=(0,y*p.rect.height/1400,p.rect.width,y2*p.rect.height/1400),matrix=fitz.Matrix(z,z))
 ims.append(Image.frombytes('RGB',(pix.width,pix.height),pix.samples))
s=Image.new('RGB',(1452,sum(im.height+3 for im in ims)),'#bbbbbb')
off=0
for im in ims:s.paste(im,(0,off));off+=im.height+3
s.save(root/'clips.png')
