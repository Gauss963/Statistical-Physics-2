from pathlib import Path
q=Path('tmp/pdfs')
p=q/'proofs.py'
s=p.read_text()
s=s[:s.index('assert [s.replace')] + r'''def clean(x):return re.sub(r'\\texorpdfstring\{[^}]*\}\{([^}]*)\}',r'\1',x).replace('--','–')
assert titles_pdf==list(map(clean,sections))
titles=list(map(clean,titles))
chstart=[0]+[target(f'chapter.{i}') for i in range(1,10)]+[toc[-1][-1]]
''' + s[s.index('secids='):]
s=s.replace('564','398').replace('558','395').replace('557','394').replace('563','397').replace('1,16','1,10').replace('n-19','n-10').replace("('imprint',4,50),('bookaid',5,88)","('library',1,19),('imprint',3,66)")
s=s[:s.index('    method=')]+"    method={11:'TikZ (calculated)'}.get(i,'TikZ')\n"+s[s.index('   else:\n    p=target'):]
s=s.replace("ng-src.count('figures/urns')-src.count('figures/directions')","src.count(r'\\label{fig:')")
s=s[:s.index('front=[')]+r'''front=[('Library',3,3),('Series',4,4),('Title',5,5),('Copyright',6,6),('Contents',7,7),('Contents',7,8),('Contents',8,9),('Notation',12,12),('Preface',10,11),('Preface',11,11)]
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
''' +s[s.index(' elif n<=394:'):]
p.write_text(s)
