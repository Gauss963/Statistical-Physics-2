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

edit(249,(r'\mathbf{e}','e'),(r'\hbar\mathbf{k} = e',r'\hbar\dot{\mathbf{k}} = e'))
edit(250,('$QM$',r'\emph{QM}'),('direction of the field $H$',r'direction of the field $\mathbf H$'))
edit(251,('S(e,',r'S(\varepsilon,'),('|e||H|','|e|H'),('/e|H|','/|e|H'),(r'Fields},\S',r'Fields}, \S'))
edit(252,(r'|e| H/\hbar)',r'|e| H/c\hbar)'),('xy-projection','$xy$-projection'),('quantity $K_z$','quantity $K_x$'),('$k_z = =$ constant',r'$k_z = \text{constant}$'),(r'H/mc\]}',r'H/mc\]in agreement with the familiar Landau formula for a free electron in a magnetic field (\emph{QM}, \S{}112).}'))

edit(253,('_{no}',r'_{n\sigma}'))
edit(254,(r'\Delta + U',r'\nabla^2 + U'),('_{sk',r'_{s\mathbf{k}'),(r'\varepsilon_s(\mathbf{k}_0) -',r"\varepsilon_{s'}(\mathbf{k}_0) -"),(r'\varepsilon_s -',r"\varepsilon_{s'} -"),("$p_{ss'}",r"$\mathbf{p}_{ss'}"))
edit(255,(r'$\Omega$',r'$\bm\Omega$'),(r'\[\Omega_',r'\[\bm\Omega_'),(r'/i(\epsilon_s -',r"/\ii(\epsilon_{s'} -"),(r'\epsilon_s(\mathbf{k}_0) -',r"\epsilon_{s'}(\mathbf{k}_0) -"),(r'\hat{H}_s$ from',r'\hat{H}_{sl}$ from'))
edit(256,(r'\hat{\pi}',r'\hat{\bm\pi}'),(r'\[\hat{\mathbf{r}}',r'\[\hat{\dot{\mathbf{r}}}'),(r'\hat{\chi}',r'\hat{\bm\chi}'),(r'\hat{L}',r'\hat{\mathbf L}'),('i. e. according to $QM$,',r'i.e.~according to \emph{QM},'))
for n in range(254,257):
 pages[n]=pages[n].replace(r'\sum'+"'" + ('_s' if n==255 else ''),r"\sum_{s'}^{\prime}").replace(r'\frac{ie}',r'\frac{\ii e}')

edit(257,(r'\mathbf{v}',r'\bm{\nu}'),('v_i =',r'\nu_i ='))
edit(258,(r"= \hat{T}_{\mathbf{a}} \hat{T}_{\mathbf{a}'}",r"= \hat{T}_{\mathbf{a}'} \hat{T}_{\mathbf{a}}"),(r'\hat{T}_a',r'\hat{T}_{\mathbf{a}}'),(r"\hat{T}_{\mathbf{r}'}",r"\hat{T}_{\mathbf{a}'}"),('ief/',r'\ii ef/'))
line(523,lambda s:s.replace('^{(1)}','^{(2)}'))
edit(260,('$K$',r'$\mathbf K$'),(' ... then',r' \dots\ then'))

b=pages[264].split(r'\fn{For example, in bismuth')[1]
pages[264]=pages[264].split(r'\fn{For example, in bismuth')[0].replace(r'\fn{1960.}',r'\fn{For example, in bismuth'+b.strip())+'\n\n'
edit(264,('1153}','1153, 1960.}'),('Let $v$ de',r'Let $\nu\,\dd\varepsilon$'),(r'\[v_F =',r'\[\nu_F ='))

edit(265,('v_F',r'\nu_F'))
edit(267,(r'\Delta_1',r'\nabla_1^2'))
edit(268,(r'\chi_{\text{ek}}',r'\chi_{\alpha\mathbf k}'))
edit(269,(r'$ = curl $',r' = \nabla\times '),('_{no}',r'_{n\sigma}'))
edit(270,(r'\int \sum_s',r'\int \sum_{s,\sigma}'),(r'\varepsilon_{ns}',r'\varepsilon_{n\sigma}'))
edit(272,(r'i \alpha x',r'\ii az^2'),(r'T^{3/2}',r'T l^{3/2}'),(r'2^{l/2}',r'2l^{3/2}'),(r' d \exp',r' \dd \exp'),(r'e^{\alpha} + 1',r'\e^{z} + 1'),(r'e^{-2\pi i \alpha}',r'\e^{-2\pi\alpha}'),(r'i e^{-\pi',r'\ii \e^{-\pi'),(r'e^{\pm i',r'\e^{\pm i'))
edit(273,(r'|\beta^{1/2}|',r'l^{3/2}|'),(r'|\beta|^{5/2}',r'l^{5/2}'),(r'aligned} \Omega &=',r'aligned} \tilde\Omega &='))
for n in [271,272,273]:
 pages[n]=re.sub(r'(?<![a-zA-Z\\])i(?= (?:l\b|\\pi|T))',r'\\ii',pages[n]).replace(r'e^{2\pi',r'\e^{2\pi').replace('_{ex',r'_{\mathrm{ex}').replace(', ex}',r', \mathrm{ex}}')

edit(274,(r'\sqrt{(2m\mu)/\hbar}',r'\sqrt{2m\mu}/\hbar'),(r'\hat{j}',r'\hat{\mathbf{j}}'),(r'\mathcal{A}',r'\Delta'),('_{ex}',r'_{\mathrm{ex}}'))
edit(275,(r'\bar{\Omega} \sim V',r'\tilde{\Omega} \sim V'),(r'^{5/2}/\hbar^2',r'^{5/2}/\hbar^3'),(r'The part $\tilde{M}',r'The part $\bar{M}'),(r'\[\tilde{M} \sim',r'\[\bar{M} \sim'),(r'V\tilde{M}',r'V\bar{M}'),(r'\bar{\Omega}/',r'\tilde{\Omega}/'),(r'/\tilde{M}',r'/\bar{M}'),(r'\sim \sim',r'\sim'))
line(790,lambda s:s+'\n'+r'\[(\partial H/\partial B)_{T,\mu}>0.\]')
edit(276,(r'\phi',r'\mathfrak H'))

addgraph(825,'electron-line-phonon','64.5')
addgraph(829,'phonon-electron-loop','64.7')
addgraph(840,'phonon-exchange','64.9')
edit(277,(r'\text{\dd ef}',r'\mathrm{def}'),(r'\dot{H}',r'\hat{H}'),(r'\Psi',r'\hat{\Psi}'))
edit(279,('P = (e -',r'P = (\varepsilon -'))
edit(280,('$h = 1',r'$\hbar = 1'),(r'\times \times',r'\times'),(r'i0. \text{sgn}',r'\ii0\cdot\operatorname{sgn}'))
for n in range(278,281):
 pages[n]=re.sub(r'(?<![a-zA-Z\\])i(?=G|D|\\Gamma|w|\(w)',r'\\ii ',pages[n])

edit(278,('For example, the first correction',r'\Needspace{10\baselineskip}For example, the first correction'))
edit(281,(r'\int_0^{|\varepsilon - \mu|} \int',r'\int \int'),(r'i0. \text{sgn}',r'\ii0\cdot\operatorname{sgn}'),(r'-im \delta',r'-\operatorname{im}\delta'),(r'\pi i Z',r'\pi \ii Z'))
edit(282,(r'Z\omega^2',r'Zw^2'),(r'\equiv v \cdot',r'\equiv \mathbf{v} \cdot'))
edit(283,(r'\omega^2',r'w^2'),(r'\[re \delta',r'\[\operatorname{re}\delta'),(r'Z^',r'Z^') if 'Z^' in pages[283] else (r"Z'^2",r"Z^{\prime 2}"))
edit(284,(r"Z'^2",r"Z^{\prime 2}"),(r'i\alpha',r'\ii \alpha'))

edit(285,(')} - 1_{ik}',')-1}_{ik}'))
edit(287,('r_{ex}',r'r_{\mathrm{ex}}'),(r'\hbar^2 en^2',r'\hbar^2\varepsilon n^2'),('large $e$',r'large $\varepsilon$'))
edit(288,(r'\sqrt{2m_e^{3/2}}',r'\sqrt{2}\,m_e^{3/2}'),('10^{18}','10^{13}'))
pages[288]=re.sub(r'(?<![a-zA-Z_\\])e\^',r'\\e^',pages[288])

edit(289,(r'\sqrt{2\pi^{3/2}\hbar^3}',r'\sqrt{2}\pi^{3/2}\hbar^3'),(r' e^{-\Delta',r' \e^{-\Delta'),(r'\mathbf{O}_h','O_h'),(r'\hat{\gamma}',r'\hat{\bm{\gamma}}'))
edit(290,(r'\omega^2 y^2 + \omega^2 z',r'\omega^2 y^2 + \omega z'),(r'e^{2\pi i/3}',r'\e^{2\pi \ii/3}'),('C_4^*','C_4^x'),(r'\hat{\mathcal{V}}',r'\hat V'))
edit(291,('D^{(9/2)}','D^{(3/2)}'),(r'\mathcal{V}',r'\hat V'),('_{1,2}(k)',r'_{1,2}(\mathbf k)'))
for n in [291,293]:
 pages[n]=re.sub(r'\bf_([xyz])',r'\\hat{j}_\1',pages[n])
edit(292,(r'\sqrt{3\beta_3}k_x',r'\sqrt{3}\beta_3 k_z'),(r'\sqrt{3\beta_2}',r'\sqrt{3}\beta_2'),(r'\sqrt{3\beta_3}ik_x',r'\sqrt{3}\beta_3\ii k_x'),(r'B = 16\beta_3^2',r'B = 16\beta_2^2'))
save()
