from show import *
import math
def pairs(c,first,last,width=685,cols=1,out='compare.png'):
 d=fitz.open(q/'chapters'/f'ch{c}.pdf')
 names={int(k.split('.')[1])+10:v for k,v in d.resolve_names().items() if k.startswith('original.')}
 n=last-first+1
 ims=[]
 for i in range(first,last+1):
  old=Image.open(f'proof/old/{i:03}.png').convert('RGB')
  a=names[i];b=names.get(i+1)
  def xy(t):
   p=t['page']
   return p,d[p].rect.height-t['to'][1]
  p,y=xy(a);p2,y2=xy(b) if b else (len(d)-1,d[-1].rect.height)
  clips=[]
  for j in range(p,p2+1):
   page=d[j]
   rect=(61,max(50,y-24) if j==p else 50,534,min(788,y2+17) if j==p2 else 788)
   if rect[3]-rect[1]<3:continue
   z=width/473
   pix=page.get_pixmap(clip=rect,matrix=fitz.Matrix(z,z))
   clips.append(Image.frombytes('RGB',(pix.width,pix.height),pix.samples))
  old=old.crop((int(.044*old.width),45,int(.97*old.width),1350));old=old.resize((width,int(old.height*width/old.width)))
  im=Image.new('RGB',(width*2+10,max(old.height,sum(v.height for v in clips)+8)),'white');im.paste(old)
  off=0
  for v in clips:
   im.paste(v,(width+5,off));off+=v.height;ImageDraw.Draw(im).line((width+5,off,width*2,off),fill='#79adbb');off+=2
  ImageDraw.Draw(im).text((0,0),str(i),fill='#c30000')
  ims.append(im)
 rows=[ims[i:i+cols] for i in range(0,len(ims),cols)]
 sheet=Image.new('RGB',((width*2+15)*cols,sum(max(im.height for im in r)+5 for r in rows)),'#b0bec6')
 top=0
 for row in rows:
  for j,im in enumerate(row):sheet.paste(im,(j*(width*2+15),top))
  top+=max(im.height for im in row)+5
 sheet.save(q/out)
if __name__=='__main__':pairs(*map(int,sys.argv[1:]))
