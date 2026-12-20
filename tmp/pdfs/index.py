from config import *
s=Path('../v5-Statistical-Physics-1/index.tex').read_text().split(r'\hypertarget')[0]
def link(m):
 a,b=m.groups()
 if not b:return r'\iref{'+a+'}'
 end=int(a[:-len(b)]+b)
 assert int(a)<end<=384,(a,b)
 return r'\mbox{\iref{%s}--\hyperlink{original.%s}{%s}}'%(a,end,b)
last=''
count=0
for n in range(395,398):
 t=(root/'layer'/f'{n:03}.txt').read_text().strip()
 for a,b in [('INDEX\n',''),('\n385\n','\n'),('386\n',''),('Index 387\n',''),('Index\n',''),('liquid 347-50,\n','liquid 347-50, '),('lower\n','lower 190-3\n'),('\n190-3\n','\n'),('for elementary excitations\n','for elementary excitations 1\n'),('\n1\n','\n'),('ofelectron','of electron'),('in quantum Fermi liquid\n','in quantum Fermi liquid 1-7\n'),('\n1-7\n','\n'),('wavesin','waves in'),('Helium I ','Helium II '),('274-7,\n','274-7, '),('A-point',r'$\lambda$-point'),('VID','VII'),('Matsubara »',r'Matsubara $\psi$'),('superconductor\nNotation','superconductor 173\nNotation'),('electrons\n173\n173','electrons 173'),('190:','190'),('Superfiluidity','Superfluidity'),('“',chr(96)*2),('”',"''"),('’',"'"),('Exchage','Exchange')]:t=t.replace(a,b)
 for k in ['Bose-Einstein','Haas-van','Electron-phonon','Ginzburg-Landau','Kramers-Kronig','Phonon-electron','Wannier-Mott']:t=t.replace(k,k.replace('-','--'))
 s+=r'\hypertarget{indexpage.%s}{}'%n+'%\n'
 for l in t.splitlines():
  if not l.strip():continue
  sub=int(l[0].islower())
  if not sub:
   initial=l.lstrip(chr(96))[0]
   if initial=='$':initial='L'
   if initial!=last and last:s+='\\smallskip\\needspace{3\\baselineskip}\n'
   last=initial
   if not re.search(r'\d',l) and 'Notation' not in l:s+='\\needspace{2\\baselineskip}\n'
  l=re.sub(r'(\d+)(?:-(\d+))?',link,l).replace('Notation xi',r'Notation \hyperlink{notation.start}{xi}')
  s+=r'\entry{%d}{%s}'%(sub,l)+'\n'
  count+=1
s+='\\end{multicols}\n\\endgroup\n'
Path('index.tex').write_text(s)
print(count,s.count(r'\iref{'),s.count('original.'))
