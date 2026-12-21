from config import *
d=fitz.open(root/'verified/main.pdf')
ns=d.resolve_names()
toc=d.get_toc()
src='\n'.join(Path(texfile(i)).read_text() for i in range(1,10))
print(len(d),[r for r in toc if r[0]==1])
print([(k,v['page']+1) for k,v in ns.items() if k.startswith(('indexpage','graph.library','graph.imprint','notation','chapter*'))])
print([(s,a,b) for s,(a,b) in enumerate(zip([r[1] for r in toc if r[0]==2],sections),1) if a!=b])
tags=re.findall(r'\\tag\{([^}]+)\}',src)
print(len(tags),len(set(t for t in tags if '.' in t)),[t for t in tags if '.' not in t])
print('solutions/problems',len(re.findall(r'\\solution\b',src)),len(re.findall(r'\\problem |\\scshape Problem\}',src)))
links=[a for p in d for a in p.get_links()]
print('links,idx',len(links),sum(a.get('nameddest','').startswith('original.') for a in links),Path('index.tex').read_text().count(r'\entry{'))
print('drawings',len(list(Path('figures').glob('*.tex'))),src.count(r'\qedgraph{'))
for i,p in enumerate(d,1):
 if i<15 or i>len(d)-4:print(i,p.get_text().strip()[:53].replace('\n',' '),p.get_text().strip()[-40:].replace('\n',' '))
