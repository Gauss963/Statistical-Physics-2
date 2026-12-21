from config import *
from collections import defaultdict
import csv
d=fitz.open(root/'verified/main.pdf')
ns=d.resolve_names()
def target(name):return ns[name]['page']+1
def write(table,header,rows):
 with open('proof/'+table+'.tsv','w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header.split());w.writerows(rows)
toc=d.get_toc()
titles_pdf=[t for level,t,page in toc if level==2]
def clean(x):return re.sub(r'\\texorpdfstring\{[^}]*\}\{([^}]*)\}',r'\1',x).replace('--','–')
assert titles_pdf==list(map(clean,sections))
titles=list(map(clean,titles))
chstart=[0]+[target(f'chapter.{i}') for i in range(1,10)]+[toc[-1][-1]]
secids=[0]*398
for i,p in enumerate(sp,1):
 for n in range(p,395):secids[n]=i
chapters=[];eq=[];sec=[];fig=[[x.title(),m,'',target('graph.'+x),'figures/'+x+'.tex','publication.tex',j,'TikZ'] for x,m,j in [('library',1,19),('imprint',3,66)]]
am=iter(sorted((int(k[4:]),v) for k,v in ns.items() if k.startswith('AMS.')))
aux=(root/'verified/main.aux').read_text()
figdest={int(i):target(k) for i,k in re.findall(r'\\newlabel\{fig:(\d+)\}.*?\{(figure\.caption\.\d+)\}',aux)}
eqpages=defaultdict(set);tags=defaultdict(list);drawings=defaultdict(list)
body={};s=0;checklogs=[]
def checklog(l):
 txt=l.read_text()
 assert not re.search('Overfull|Underfull|Missing character|Warning:|^!',txt,re.M),l
 checklogs.append(l)
checklog(root/'verified/main.log')
for c in range(1,10):
 file=texfile(c);src=Path(file).read_text()
 start=s+1;ne=len(eq);nf=len(fig)
 parsed=[]
 for j,l in enumerate(src.splitlines(),1):
  if '% Source PDF' in l:
   n=int(l.split()[-1]);parsed.append(n);body[n]=(c,j)
  if l.startswith(r'\section'):
   s+=1
   assert n==sp[s-1],(n,s,sp[s-1])
   sec.append([s,titles_pdf[s-1],c,n,n-10,target(f'section.{c}.{s}'),file,j])
  for t in re.findall(r'\\tag\{([^}]+)\}',l):
   _,a=next(am);p=a['page']+1
   if '.' in t:assert int(t.split('.')[0])==s,(n,s,t)
   eq.append([t,s,n,n-10,p,file,j]);tags[n].append(t);eqpages[n].add(p)
  for stem in re.findall(r'\\qedgraph\{([^}]+)\}|\\input\{figures/([^}]+)\}',l):
   x=''.join(stem)
   if x.startswith('fig'):
    i=int(x[3:]);p=figdest[i];m=figpages[i-1];label='Fig. '+str(i)
    method={11:'TikZ (calculated)'}.get(i,'TikZ')
   else:
    p=target('graph.'+x);m=n;label=x;method='TikZ'
   fig.append([label,m,m-10,p,'figures/'+x+'.tex',file,j,method])
   drawings[m].append([label,p])
 assert parsed==list(range(starts[c],starts[c+1]))
 nch=len(eq)-ne;ng=len(fig)-nf
 apart=''
 if c:
  filepart=root/f'independent/build/part-{c}.pdf'
  checklog(filepart.with_suffix('.log'))
  part=fitz.open(filepart)
  apart=len(part)
  assert [a[1] for a in part.get_toc()]==[titles[c]]+titles_pdf[start-1:s]
  assert {k for k in part.resolve_names() if k.startswith('original.')}=={f'original.{n-10}' for n in parsed}
  assert len([k for k in part.resolve_names() if k.startswith('AMS.')])==nch
  assert sum(len(re.findall(r'Fig\.\s*\d+',p.get_text())) for p in part)>=src.count(r'\label{fig:')
  assert f'§{start}.' in part[0].get_text()
 chapters.append([c,titles[c],file,start,s,starts[c],starts[c+1]-1,chstart[c],chstart[c+1]-1,nch,ng,len(re.findall(r'\\solution\b',src)),apart])
write('chapters','chapter title file first_section last_section first_scan last_scan first_pdf last_pdf tags figures solutions standalone_pages',chapters)
write('equations','tag section scan folio pdf file line',eq)
write('sections','section title chapter scan folio pdf file line',sec)
write('figures','label scan folio pdf file parent line method',fig)
front=[('Library',3,3),('Series',4,4),('Title',5,5),('Copyright',6,6),('Contents',7,7),('Contents',7,8),('Contents',8,9),('Notation',12,12),('Preface',10,11),('Preface',11,11)]
pages=[]
for n in range(1,398):
 f='';j='';folio='';section='';y=0
 if n<=10:
  title,a,b=front[n-1];k=a
  folio='i ii iii iv v vi vii xi ix x'.split()[n-1]
  f=('publication.tex' if n<=4 else 'main.tex' if n<=7 else 'notation.tex' if n==8 else 'preface.tex')
  j=next((j for j,l in enumerate(Path(f).read_text().splitlines(),1) if l.startswith('% Source PDF '+str(n)) or (f=='main.tex' and l==r'\tableofcontents')),1)
  if n in (1,3):drawings[n]=[[fig[n//2][0],k]]
  if n==1:a=1
 elif n<=394:
  c,j=body[n];f=texfile(c);title=titles[c];folio=n-10
  dest='original.'+str(folio);k=target(dest)
  y=round(d[k-1].rect.height-ns[dest]['to'][1],1)
  b=target('original.'+str(folio+1)) if n+1<starts[c+1] else chstart[c+1]-1
  here=[r[0] for r in sec if r[3]==n]
  section=' '.join(map(str,here or [secids[n]]))
  if n==394:title="Blank";section=""
  if n+1<starts[c+1] and ns['original.'+str(folio+1)]['to'][1]>746 and b>k:b-=1
  a=k
 else:
  title='Index';f='index.tex';folio=n-10;k=a=target(f'indexpage.{n}')
  b=target(f'indexpage.{n+1}') if n<397 else len(d)
  j=next(j for j,l in enumerate(Path(f).read_text().splitlines(),1) if 'indexpage.'+str(n) in l)
 if k:
  q=[a,b]+list(eqpages[n])+[v for _,v in drawings[n]]
  a=min(q);b=max(q)
 pages.append([n,folio,title,section,k or '',a or '',b or '',f,j,','.join(tags[n]),','.join(l for l,p in drawings[n]),y])
write('pages','scan folio title section anchor_pdf first_pdf last_pdf file line tags drawings anchor_y_pt',pages)
print('compiled',len(checklogs),'logs OK')
print('coverage',set(range(1,len(d)+1))-{j for row in pages if row[4] for j in range(row[5],row[6]+1)})
print('equation tags',len(eq),'figures',len(fig),'sections',len(sec))
print('spreads',[(r[0],r[5],r[6]) for r in pages if r[4] and r[6]-r[5]>2])
print('sections',[(s,n,p) for s,t,c,n,f,p,r,l in sec if not pages[n-1][5]<=p<=pages[n-1][6]])
for f in list(Path('.').glob('*.tex'))+list(Path('figures').glob('*.tex'))+[Path('tools/chapter.py')]:
 assert f.read_bytes()==(root/'independent'/f).read_bytes(),f
