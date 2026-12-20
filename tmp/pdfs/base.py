from config import *
import sys
c=int(sys.argv[0].rsplit('/c',1)[-1].split('.')[0])
raw=(root/texfile(c)).read_text()
pages={int(i):'% Source PDF '+i+'\n'+t for i,t in re.findall(r'% Source PDF (\d+)\n(.*?)(?=% Source PDF |\Z)',raw,re.S)}
assert pages and list(pages)==list(range(starts[c],max(pages)+1))
def page(i,f):
 pages[i]=f(pages[i])
def edit(i,*pairs):
 for a,b in pairs:
  if a not in pages[i]:print('MISS',i,a[:80])
  pages[i]=pages[i].replace(a,b)
def line(n,v):
 l=raw.splitlines()[n-1]
 i=int(raw.splitlines()[0].split()[-1])+sum(a.startswith('% Source PDF') for a in raw.splitlines()[1:n])
 assert l and pages[i].count(l)==1,(n,i,l[:50])
 edit(i,(l,v(l) if callable(v) else v))
def common(s):
 s=s.replace(r'^\dagger','^+').replace(r'^{\dagger}','^+').replace(r'\text{tr}',r'\tr ').replace(r'\text{tr }',r'\tr ').replace(r'\text{Tr}',r'\Tr ').replace(r'\text{const}',r'\const ').replace(r'\text{sin}',r'\sin ').replace(r'\text{cos}',r'\cos ')
 s=re.sub(r'(?<!\\emph\{)\b(QE|Elasticity|Fields|Mechanics|Electrodynamics|Quantum Mechanics)(?=, \\S)',r'\\emph{\1}',s)
 s=re.sub(r'(?<![a-zA-Z\\])e\^(?=\{[+-]?\\ii\b)',r'\\e^',s)
 s=re.sub(r'(?<![a-zA-Z\\])i(?=\\(?:hat|partial|delta|gamma|alpha|hbar|chi|sigma|beta|varepsilon|epsilon|eta|mathbf|bm|varphi)\b|[kp][x_]|0\b)',r'\\ii ',s)
 s=s.replace('\u00a0',' ')
 s=re.sub(r' {3,}',r' ',s)
 s=s.replace(r'\epsilon',r'\varepsilon')
 s=re.sub(r'\\sqrt\{\((\d+\\(?:omega|pi))\)\}',r'\\sqrt{\1}',s)
 s=re.sub(r'\\S\{\}(\d+)-(\d+)',r'\\S{}\1--\2',s)
 s=re.sub(r'\\(?:text|operatorname)\{(sin|cos|tan|cot|log|exp|lim|max|min|ln|tanh|sinh|cosh)\s*\}',r'\\\1 ',s)
 s=s.replace(r'\tag{',r'\tag{')
 s=re.sub(r'\\\]\n\n(?=% Source PDF \d+\n\\origpage\{\d+\}%\n[a-z])',r'\\]\n',s)
 return final(s)
def save():
 s=common(''.join(pages.values()))
 Path(texfile(c)).write_text(s)
_normal=common
def common(s):
 s=re.sub(r'(?<!\\emph\{)\b(QE|Elasticity|Fields|Mechanics|Electrodynamics|Quantum Mechanics)(?=,? \(\d)',r'\\emph{\1}',s)
 s=re.sub(r'(?<![A-Za-z\\])i(?=e_|f_|m\\phi|\\xi|\\rho|\\sqrt|\^l|\\lambda|\(-1\)|\(\\rho)',r'\\ii ',s)
 s=s.replace(r'\frac{i}{',r'\frac{\ii}{').replace(r'e^{\pm \ii',r'\e^{\pm \ii')
 return _normal(s)
# The printed edition repeats the operator across a line break.
common0=common
def common(s):
 s=re.sub(r' ([+-]) *\\\\\s*&?\s*(?=\1)',r' \\\\ &{}',s)
 s=re.sub(r'(?<!\\)e\^\{([+-]?)i(?=[^a-zA-Z])',r'\\e^{\1\\ii ',s)
 return common0(s)
common1=common
def common(s):
 s=common1(s)
 s=re.sub(r"(?<![\\a-zA-Z])e\^\{([+-]?)\\ii\b",r"\\e^{\1\\ii",s)
 s=re.sub(r"\\e\^\{([+-]?)i(?=[(mpkt\\])",r"\\e^{\1\\ii ",s)
 s=s.replace(r'\sqrt{(2\varepsilon)}',r'\sqrt{2\varepsilon}')
 s=re.sub(r"^\\section\{([^{}]+)\}\\fn\{([^\n]*)\}$",r"\\section[\1]{\1\\protect\\footnotemark}\\footnotetext{\2}",s,flags=re.M)
 s=re.sub(r"(?<![a-zA-Z\\])i(?= *\\(?:nabla|left|psi|frac|delta|gamma)\b|\[\\|m\^2\\psi)",r'\\ii ',s)
 s=re.sub(r"'_(\\[A-Za-z]+)(?= *\^)",r"_\1'",s)
 s=re.sub(r"\^\{([^{}]*)\}'\s*\^(\*)",r"^{\1\\prime *}",s)
 return final(s)
common2=common
def common(s):
 s=re.sub(r'\\lead\{(It|In|So)\} (HAS|THE|FAR)\b',lambda m:r'\lead{'+m[1]+' '+m[2].lower()+'}',s)
 return common2(s)
common3=common
def common(s):
 s=common3(s)
 s=s.replace(r'\par\medskip\centerline{\scshape Problem}',r'\par\Needspace{7\baselineskip}\medskip\centerline{\scshape Problem}')
 s=re.sub(r'\\begin\{gathered\}(.*?)\\end\{gathered\}',lambda m:m[0].replace(r'\\ &{}',r'\\ {}') if 'begin{' not in m[1] else m[0],s,flags=re.S)
 s=re.sub(r'\\times\s*\\\\\s*(&?(?:\\quad)?)\s*\\times',r'\\\\ \1{}\\times',s)
 return s
common4=common
def common(s):
 s=common4(s)
 s=s.replace(r'_\ii ',r'_i').replace(r'_{\ii ',r'_{i').replace(r'_{cl}',r'_{\mathrm{cl}}')
 s=re.sub(r'(?<![\\A-Za-z])d *(?=\\(?:log|arctan|arcsin|tau|mu|varphi|phi|theta|omega|psi|epsilon|alpha|beta|chi)\b)',r'\\dd ',s)
 return s
def together(n,*ids):
 a=pages[n]
 t=''
 for i in ids:
  t+=r'''\begin{figure}[htbp]
  \centering\input{figures/fig%03d}
  \caption{}\label{fig:%d}
\end{figure}
'''%(i,i)
 r1='\\begin{figure}[htbp]\n  \\centering\n'+'\\hfill%\n'.join(r'\begin{minipage}[b]{%.3f\linewidth}\centering\input{figures/fig%03d}\caption{}\label{fig:%d}\end{minipage}'%(.985/len(ids),i,i) for i in ids)+'\n\\end{figure}\n'
 edit(n,(t,r1))
common5=common
def common(s):
 s=common5(s)
 s=re.sub(r'(?<!\\emph\{)\b(QM|RQT|ECM|FM)(?=[ ,])',r'\\emph{\1}',s)
 s=s.replace('= = ','= ').replace(' + + ',' + ')
 s=re.sub(r'(?<![A-Za-z\\_])i(?= *(?:\\(?:langle|hat|frac|omega|varepsilon|delta|tau|partial|sigma|pi|mathbf|bm|hbar|psi|Psi|left|int|sum|gamma|nabla)\b|0\b))',r'\\ii ',s)
 return s
def addgraph(n,name,tag='',replace=False):
 t=r'\[\qedgraph{'+name+'}'+(r'\tag{'+tag+'}' if tag else '')+r'\]'
 line(n,lambda s:(s+'\n' if not replace else '')+t)
def splitmath(n,sep,where=1):
 def f(s):
  a=s.split(sep)
  s=sep.join(a[:where])+r'\\ \quad{}'+sep+sep.join(a[where:])
  return s.replace(r'\[',r'\[\begin{gathered}').replace(r'\tag',r'\end{gathered}\tag') if r'\tag' in s else s.replace(r'\[',r'\[\begin{gathered}').replace(r'\]',r'\end{gathered}\]')
 line(n,f)
