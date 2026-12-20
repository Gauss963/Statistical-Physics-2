from config import *
a,b=[(root/'layer'/f'{n:03}.txt').read_text() for n in (9,10)]
a=a.split('\n',1)[1].rsplit('\n',1)[0].replace('Tegarding','regarding').replace('superfiuidity','superfluidity')
b=b.split('\n',1)[1].split('April 1977')[0].replace('Dzyaloshinskil','Dzyaloshinskii')
s='% Source PDF 9\n\\frontchapter{Preface}\n'+a+'\n% Source PDF 10\n'+b
s=s.replace('-\n','').replace('’',"'").replace('—','---').replace('As a brief',r'\lead{As a} brief').replace('Dzyaloshinskii',r'Dzyaloshinski\u{\i}')
for t in ['For example','The Green','For similar','In respect','Finally,','This is Volume','L. D. Landau is','We should']:s=s.replace('\n'+t,'\n\n'+t)
for t in ['Course of\nTheoretical Physics','Course of Theoretical Physics','Statistical Physics being','Course.','Electrodynamics of Continuous Media','Quantum Field Theoretical\nMethods in Statistical Physics']:
 t=t.replace(' being','')
 s=s.replace(t,r'\emph{'+t+'}')
s+=r'''
\medskip
\noindent\emph{April 1977}\hfill
\begin{tabular}[t]{@{}l@{}}
E. M. \textsc{Lifshitz}\\
L. P. \textsc{Pitaevski\u{\i}}
\end{tabular}
'''
Path('preface.tex').write_text(s)
