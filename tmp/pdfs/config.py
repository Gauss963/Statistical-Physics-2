from pathlib import Path
import re,json,fitz
root=Path('tmp/pdfs')
fitz.TOOLS.mupdf_display_errors(False)
source='Statistical-Physics-2.pdf'
starts=[0, 11, 38, 95, 151, 163, 233, 294, 324, 370, 395]
titles=['', 'The Normal Fermi Liquid', "Green's Functions in a Fermi System at \\texorpdfstring{$T=0$}{T = 0}", 'Superfluidity', "Green's Functions at Non-zero Temperatures", 'Superconductivity', 'Electrons in the Crystal Lattice', 'Magnetism', 'Electromagnetic Fluctuations', 'Hydrodynamic Fluctuations']
def texfile(i):return f'chapter{i}.tex' if i else 'introduction.tex'
sp=[];sections=[]
for l in (root/'sections').read_text().splitlines():
 p,n,t=re.match(r'(\d+) §(\d+)\. (.*)',l).groups()
 sp.append(int(p));sections.append(t)
figpages=[52,97,125,128,167,197,200,202,205,238,239,240,240,249,273,276,348,355]
def final(s):
 s=re.sub(r"('+)(_(?:\{[^{}]+\}|[a-zA-Z0-9]))(?= *\^)",r'\2\1',s)
 s=re.sub(r"(\\mathcal\{E\}|[pv])_(\d)'_\{(\\m(?:ax|in))\}",r"\1'_{\2\,\3}",s)
 s=re.sub(r'\\(?:text|mathrm|operatorname)\{(\\nabla[^{}]*)\}',r'\1 ',s)
 return s
_clean=final
def final(s):
 s=_clean(s)
 s=re.sub(r"('+)\s*\^(\{[^{}]+\}|\\[A-Za-z]+|[0-9A-Za-z*])",lambda m:"^{"+(r"\prime "*len(m[1]))+m[2].strip('{}')+"}",s)
 s=re.sub(r'(?<![a-zA-Z\\])d\s*(?=\\(?:cos|sin|ln|Gamma|mathscr|Phi|Delta|Theta|Pi|Sigma|bm|varepsilon|ell|bar|dot|hat)(?![A-Za-z]))',r'\\dd ',s)
 return s
def movenote(t,anchor,key):
 off=t.index('\\fn{'+key);start=off+3
 level=0
 for i in range(start,len(t)):
  level+=(t[i]=='{')-(t[i]=='}')
  if not level:break
 note=t[off:i+1]
 return (t[:off]+t[i+1:]).replace(anchor,anchor+note,1)
_base=final
def final(s):
 h={'THE BORN CASE':'The Born case','LONDON CASE':'London case','PIPPARD CASE':'Pippard case'}
 s=re.sub(r'^(?:[A-Z -]{5,})$',lambda m:r'\subsection*{'+h.get(m[0],m[0].capitalize())+'}',s,flags=re.M)
 s=re.sub(r'\\S\{\}\\S\{\}(\d+)-(?=\d)',r'\\S{}\\S{}\1--',s)
 return _base(s)
