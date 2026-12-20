from base import *

edit(234,(r'function $\varepsilon_s',r'function $\varepsilon=\varepsilon_s'),(r'\{i(',r'\{\ii ('))
edit(236,(r'= \hat{\mathbf{r}}$ in',r'= \dot{\hat{\mathbf{r}}}$ in'),(r'\sum_s \langle',r"\sum_{s'} \langle"),(r'+ i \e',r'+ \ii \e'),(r'| \Omega',r'| \bm{\Omega}'),(r'\hat{\Omega}',r'\hat{\bm{\Omega}}'))
line(76,r'The matrix elements of $\dot{\hat{\bm\Omega}}$ are related to those of $\hat{\bm\Omega}$ by')
edit(237,(r'\hat{\hat{\Omega}}',r'\dot{\hat{\bm\Omega}}'),(r'\hat{\Omega} |',r'\bm\Omega |'),(r'$\hat{\Omega}$ has',r'$\dot{\hat{\bm\Omega}}$ has'),(r'\hat{\Omega}',r'\hat{\bm\Omega}'),(r'(i/\hbar)',r'(\ii/\hbar)'))
for i,t in enumerate(pages[237].splitlines()):
 if 'tag{55.15}' in t or t.startswith(r'\[\langle'):
  pages[237]=pages[237].replace(t,t.replace(r'| \bm\Omega',r'| \dot{\bm\Omega}',1))
edit(238,(r'\[H_{sl}',r'\[\hat H_{sl}'),(r'\sigma \times',r'\bm\sigma \times'),(r'$\sigma$ is',r'$\bm\sigma$ is'),(r'spinors $\psi_{sk\alpha}^*$',r'spinors $\psi_{sk\alpha}$'),(r'_{so',r'_{s\sigma'),('(-k)',r'(-\mathbf{k})'),('}(k)',r'}(\mathbf{k})'),('$-k$',r'$-\mathbf{k}$'),('$k$',r'$\mathbf{k}$'))
edit(239,('c_8','c_3'),(r'e^{2\pi i n',r'\e^{2\pi \ii n'))
edit(240,(r'K_n) \pm \\',r'K_n)] \\'),('signs + and -','signs $+$ and $-$'),('of 2 $|','of $2|'))
for n in range(233,242):
 pages[n]=pages[n].replace('_{sk',r'_{s\mathbf{k}').replace("_{s'k",r"_{s'\mathbf{k}").replace("i. e. ","i.e.~").replace('e^{ika',r'\e^{\ii ka')

edit(242,(r'\hat{p}',r'\hat{\mathbf{p}}'),(r'- -\epsilon_v',r"- \epsilon_{s'}"),('i. e. ','i.e.~'))
edit(243,(r'ief/',r'\ii ef/'),('_{sk}',r'_{s\mathbf{k}}'),(r'^{ik \cdot',r'^{\ii \mathbf{k} \cdot'))
edit(244,(r'\hat{\Omega}',r'\hat{\bm\Omega}'),(r'= i(e',r'= \ii(e'),('strength $H$',r'strength $\mathbf{H}$'))
line(233,lambda s:s.replace(r'\hat{\mathbf{K}}',r'\hat{\dot{\mathbf K}}').replace(r'\hat{\mathbf{r}}',r'\hat{\dot{\mathbf r}}'))
edit(245,(r'\hbar\mathbf{c}',r'\hbar c'),(r'|e/\hbar/2mc|',r'|e|\hbar/2mc'),(r'\sigma\cdot',r'\bm\sigma\cdot'),(r'where $\sigma$',r'where $\bm\sigma$'),(r'\sigma \rightarrow -\sigma',r'\bm\sigma \rightarrow -\bm\sigma'))
edit(246,('v_t','v_i'),('A_t','A_i'),(r'\times \nabla\times  \mathbf{A}',r'\times(\nabla\times\mathbf{A})'))
save()
