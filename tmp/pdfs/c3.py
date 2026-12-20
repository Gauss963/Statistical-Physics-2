from base import *
line(221,lambda s:s.replace(r"\mathbf{r}'",r'\mathbf{r}^{\prime}'))
pages[138]=pages[138].split(r'\[\begin{array}')[0]
edit(138,('chain diagrams\n\n','chain diagrams\n\\[\\qedgraph{normal-chains}\\]\n'),('opposite directions:\n\n','opposite directions:\n\\[\\qedgraph{anomalous-chains}\\]\n'))
pages[138]+=r'''\[\qedgraph{bose-notation}\tag{33.6}\]
Then the foregoing assertions can be written as graphical equations consisting of skeleton diagrams:
\[\left.\qedgraph{bose-system}\right\}\tag{33.7}\]
Cf.~the analogous equation (14.4). In analytical form, these equations give\fn{A similar system of equations could be written for $G$ and $F^+$, differing from (33.8) only by the interchange of $\Sigma_{02}$ and $\Sigma_{20}$. Since $F=F^+$, this proves (33.2).}
\[\left.\begin{aligned}
G(P)&=[1+\Sigma_{11}(P)\,G(P)+\Sigma_{20}(P)\,F(P)]\,G^{(0)}(P),\\
F(P)&=G^{(0)}(-P)[\Sigma_{11}(-P)\,F(P)+\Sigma_{02}(P)\,G(P)].
\end{aligned}\right\}\tag{33.8}\]
'''

save()
