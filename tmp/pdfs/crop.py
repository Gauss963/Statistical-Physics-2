from show import *
d=fitz.open(q/'test.pdf')
c=int(sys.argv[2]);N=int(sys.argv[1])
w,h=730,515
o=Image.new('RGB',(w*c,h*((len(d)+c-1)//c)),'#dedede')
for j,p in enumerate(d):
 pix=p.get_pixmap(matrix=fitz.Matrix(2.75,2.75))
 im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
 im=im.crop(ImageChops.invert(im).getbbox())
 im.thumbnail((w-48,h-30))
 x=j%c*w;y=j//c*h
 o.paste('white',(x,y,x+w-2,y+h-2))
 o.paste(im,(x+(w-im.width)//2,y+(h-im.height)//2))
 ImageDraw.Draw(o).text((x+5,y+5),str(N+j),fill='red')
o.save(q/'figs.png')
