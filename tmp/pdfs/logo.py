from config import *
import cv2,numpy as np
p=fitz.open(source)
for i,box,name,dim in [(1,(.381,970,.515,1092),'library',2.5),(3,(.461,1142,.562,1237),'imprint',1.9)]:
 page=p[i-1];w,h=page.rect.width,page.rect.height
 x,y,r,b=box
 im=page.get_pixmap(clip=(x*w,y*h/1400,r*w,b*h/1400),matrix=fitz.Matrix(7,7),colorspace=fitz.csGRAY)
 m=np.frombuffer(im.samples,dtype=np.uint8).reshape(im.height,im.width)
 cv2.imwrite(f"tmp/pdfs/{name}.png",m)
 cs,_=cv2.findContours(cv2.threshold(m,145,255,cv2.THRESH_BINARY_INV)[1],cv2.RETR_LIST,cv2.CHAIN_APPROX_SIMPLE)
 out=[f'% Pergamon device, traced from scan {i}.',r'\begin{tikzpicture}[x=%.6fcm,y=-%.6fcm]'%(dim/im.width,dim/im.width),r'\fill[even odd rule]']
 for c in cs:
  if abs(cv2.contourArea(c))<3:continue
  pts=cv2.approxPolyDP(c,.72,True)[:,0]
  out.append('--'.join(f'({x},{y})' for x,y in pts)+'--cycle')
 Path(f'figures/{name}.tex').write_text('\n'.join(out)+';\n\\end{tikzpicture}\n')
