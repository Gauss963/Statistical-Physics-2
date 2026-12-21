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

edit(98,(r'\dd t.',r'\dd \tau.'),('-d/T',r'-\Delta/T'),(r'\frac{d}',r'\frac{\Delta}'),(r'\frac{\dd^2}',r'\frac{\Delta^2}'))
edit(99,(r'[\mathbf{P}_0 + M\mathbf{v}]',r'\mathbf{P}_0 + M\mathbf{v}'))
edit(101,('v_n',r'\mathbf v_n'),('v_s',r'\mathbf v_s'),('i. e.','i.e.'))
for n in (101,102):edit(n,('_{ph}',r'_{\mathrm{ph}}'))
for n in (102,103):edit(n,(r'\bar{p}^2',r'\overline{p^2}'))
edit(102,('-d/T',r'-\Delta/T'))
edit(104,(r'\Delta\phi',r'\nabla^2\phi'))
edit(105,(r'\dd^3 \mathbf{x}_1',r'\dd^3 x_1'),(r'\hbar/2i',r'\hbar/2\ii'))
line(200,lambda s:s.replace(r'of $\hat{q}$ and $\hat{v}$',r'of $\hat{q}$ and $\hat{\mathbf j}$'))
for n in (106,108):edit(n,(r'\hat{q}',r'\hat{\rho}'),(r'\hat{v}',r'\hat{\mathbf v}'))
edit(107,(r'\cdot \rho \hat',r'\cdot \hat{\rho} \hat'),('iA_',r'\ii A_'),(r'\begin{aligned}\hat{\phi}',r'\left.\begin{aligned}\hat{\phi}'),(r'\end{aligned}\tag{24.10}',r'\end{aligned}\right\}\tag{24.10}'))
edit(108,(r'\hat{c}_k',r'\hat{c}_{\mathbf k}'),(r'\hat{a}_{p_1}^+ \hat{a}_{p_2}^+ \hat{a}_{p_3} \hat{a}_{p_4}',r"\hat{a}_{\mathbf p'_1}^+ \hat{a}_{\mathbf p'_2}^+ \hat{a}_{\mathbf p_2} \hat{a}_{\mathbf p_1}"))
for n in [108,109]:
 edit(n,(r'\hat{a}_p',r'\hat{a}_{\mathbf p}'))
edit(109,(r'\hat{a}_{-p}',r'\hat{a}_{-\mathbf p}'),(r'\sum_{p',r'\sum_{\mathbf p'),(r'N_p',r'N_{\mathbf p}'))
line(277,r"\[\hat b_{\mathbf p}\hat b_{\mathbf p'}-\hat b_{\mathbf p'}\hat b_{\mathbf p}=0,\qquad \hat b_{\mathbf p}\hat b_{\mathbf p'}^+-\hat b_{\mathbf p'}^+\hat b_{\mathbf p}=\delta_{\mathbf p\mathbf p'}.\]")

edit(111,(r'\sum_p',r'\sum_{\mathbf p\ne 0}'),('b_p',r'\hat b_{\mathbf p}'),('momentum $p$',r'momentum $\mathbf p$'),('values of $p$',r'values of $\mathbf p$'))
for n in [111,112]:
 pages[n]=pages[n].replace('_{-p}',r'_{-\mathbf p}').replace('_{p ',r'_{\mathbf p ').replace('_p',r'_{\mathbf p}')
edit(113,(r'\Psi(t, r)',r'\hat{\Psi}(t,\mathbf r)'))
edit(114,(r'| \mathcal{E} |',r'| \hat{\mathcal{E}} |'),(r'\frac{it}',r'\frac{\ii t}'))
edit(115,(r'-i\Phi',r'-\ii\Phi'))
edit(116,(r'j_{\text{cond}}',r'\mathbf j_{\text{cond}}'),(r'v_s',r'\mathbf v_s'),(r'$\Psi$',r'$\hat{\Psi}$'))
edit(117,(r'operator corresponding to $\mathcal{E}$',r'operator corresponding to $\mathcal{E}$'),(r'\Psi',r'\hat{\Psi}'),(r'\exp i\Phi',r'\exp\ii\Phi'))
for i in [398,400,405,406]:
 a=raw.splitlines()[i-1].replace(r'\Psi',r'\hat{\Psi}').replace(r'\exp i\Phi',r'\exp\ii\Phi')
 edit(117,(a,a.replace(r'\Phi',r'\hat{\Phi}')))
edit(118,(r'\hat{c}_p^+ \hat{c}_p^- \rangle \e^{-ip',r'\hat{c}_p^+ \hat{c}_p \rangle \e^{-\ii\mathbf p'),(r'\hat{c}_p^+ \hat{c}_p^-',r'\hat{c}_p \hat{c}_p^+'),(r'\e^{ip',r'\e^{\ii\mathbf p'),('_p',r'_{\mathbf p}'))
edit(120,(r'2\alpha}',r'2\nu}'))
for n in range(113,121):
 pages[n]=pages[n].replace(r'\mathcal{E}',r'\Xi')


note=raw.splitlines()[470].split('} ',1)[1].split('} The liquid')[0]
edit(121,(r'curl $',r'$\nabla\times '),(r'\Omega',r'\bm{\Omega}'),(r'large $\bm{\Omega}',r'large $\Omega'),('\n'+r'\textsuperscript{||} '+note,''),('infinitesimal thickness.',r'infinitesimal thickness.\fn{'+note+'}'))
edit(124,(r'curl $',r'$\nabla\times '),(r'_s = 2\Omega',r'_s = 2\bm{\Omega}'),(r'= v \cdot',r'= \nu \cdot'),(r'2\pi v ',r'2\pi \nu '),('$v$ is the distribution',r'$\nu$ is the distribution'),(r'\[v = m',r'\[\nu = m'))
edit(125,('v_r',r'\mathbf v_s'),(r'\theta',r'\vartheta'),(r'\dd l \times',r'\dd \mathbf l \times'),(r'$\dd l$',r'$\dd \mathbf l$'))
edit(126,(r'(\omega/2R_0)',r'(\kappa/2R_0)'),(r'\[v =',r'\[\mathbf v ='),(r') b \log',r') \mathbf b \log'),(r'$b',r'$\mathbf b'),(r'$r',r'$\mathbf r'),(r'\exp[i',r'\exp[\ii '),(r'} \omega ',r'} \kappa '),(r'\dd r/',r'\dd \mathbf r/'),(r'\omega r',r'\omega \mathbf r'),(r'\frac{b}',r'\frac{\mathbf b}'),(r'= t \times n',r'= \mathbf t \times \mathbf n'),(r'where $t$ and $n$',r'where $\mathbf t$ and $\mathbf n$'),(r'^2 r ',r'^2 \mathbf r '),('= n/R',r'= \mathbf n/R'),('$t = t_s',r'$\mathbf t = \mathbf t_z'),(r'\[b/',r'\[\mathbf b/'),(r't_s \times',r'\mathbf t_z \times'),(r'\times r',r'\times \mathbf r'))
line(582,r'\[\Xi=\sqrt{n}\,\e^{\ii\phi} f(r/r_0),\quad r_0=\hbar/\sqrt{2mU_0n},\tag{30.3}\]')
edit(127,(r'\Delta',r'\nabla^2'),(r'\Psi',r'\hat{\Psi}'))
line(604,r'\[\Xi=\sqrt{n}+A\e^{\ii(\mathbf k\cdot\mathbf r-\omega t)}+B^*\e^{-\ii(\mathbf k\cdot\mathbf r-\omega t)},\]')
edit(128,(r'\mathcal{E}',r'\Xi'),(r'p = \hbar k',r'\mathbf p = \hbar\mathbf k'))


edit(129,(r"\Psi'' + ",r"\hat{\Psi}^{\prime+}"),(r"\Psi''",r"\hat{\Psi}'"),(r"\Psi' + ",r"\hat{\Psi}^+"),(r"\Psi'(X",r"\hat{\Psi}(X"),('iG(',r'\ii G('),('in_0',r'\ii n_0'),(r'i \lim',r'\ii \lim'))
edit(130,(r'. \quad |',r'.'),(r'\delta(\omega)$',r'\delta(\omega)\,\delta(\mathbf p)$'),('in_0',r'\ii n_0'))
edit(131,(r"\hat{\Psi}''",r"\hat{\Psi}^{\prime+}"),('iF',r'\ii F'),(r'i\mu',r'\ii\mu'))
edit(132,(r"\dot{\Psi}''(X",r"\hat{\Psi}^{\prime+}(X"),(r"\ddot{\Psi}''(X",r"\widetilde{\hat{\Psi}}^{\prime+}(X"),(r"\dot{\Psi}''(-X",r"\hat{\Psi}'(-X"),(r"creation operator $\dot{\Psi}''",r"creation operator $\hat{\Psi}^{\prime+}"),(r"\dot{\Psi}''",r"\hat{\Psi}'"),(r"\dot{\Psi}",r"\hat{\Psi}"),(r"\ddot{\Psi}",r"\widetilde{\hat{\Psi}}"),(r'\mathcal{E}',r'\Xi'),('iF',r'\ii F'),(r'\tilde{\psi}',r'\widetilde{\hat{\psi}}'),('a_p',r'\hat a_p'),(r'\tilde{a}',r'\widetilde{\hat a}'),('_p',r'_{\mathbf p}'),('ip ',r'\ii\mathbf p '))
line(698,r'''\[G^{(0)}(t,\mathbf r)=\left\{\begin{array}{cl}
\displaystyle -\ii\int\exp\left[-\ii\frac{p^2}{2m}t+\ii\mu t+\ii\mathbf p\cdot\mathbf r\right]\frac{\dd^3p}{(2\pi)^3} &\text{for } t>0,\\[4pt]
0&\text{for } t<0.
\end{array}\right\}\tag{31.20}\]''')
line(702,r'\[\int_0^\infty\e^{\ii\alpha t}\dd t=\frac{\ii}{\alpha+\ii0},\tag{31.21}\]')
edit(133,(r'\Psi^{(0)}',r'\hat{\Psi}^{(0)\prime}'),(r'i\mu ',r'\ii\mu '),(r'-i \int',r'-\ii \int'),(r'$e^',r'$\e^'))
edit(134,(r'\hat{\partial}',r'\hat{\rho}'),(r'\hat{e}',r'\hat{c}'),('2iu',r'2\ii u'),(r'\mathcal{V}',r'\hat{V}'),(r'\Psi',r'\hat{\Psi}'),(r'\mathcal{E}',r'\Xi'))
addgraph(734,'bose-vertices','32.2')
edit(135,(r'\mathcal{E}',r'\Xi'),('iG',r'\ii G'),('iU',r'\ii U'),(', q)',r', \mathbf q)'),(', p)',r', \mathbf p)'))
addgraph(746,'closed-bose-line')
addgraph(750,'bose-time-loop')
edit(136,(r"\Psi'' +",r"\Psi^{\prime+}"),(r"\Psi' +",r"\Psi^{\prime+}"),(r"\Psi''",r"\Psi^{\prime+}"),(r"\Psi",r"\hat{\Psi}"),(r'\mathcal{V}',r'\hat{V}'),('iU',r'\ii U'))
addgraph(762,'bose-sigma','33.1')
line(768,lambda s:s+r'''
\[\qedgraph{bose-sigma-normal}\tag{33.4}\]
\[\qedgraph{bose-sigma-anomalous}\tag{33.5}\]''')


edit(133,(r'\i\ii',r'\ii'))
edit(139,('P^2','p^2'),(r"\Psi''",r"\Psi^{\prime+}"),(r'\Psi',r'\hat{\Psi}'),(r'\Phi',r'\hat{\Phi}'))
edit(140,(r'i \lim',r'\ii \lim'))
edit(143,(r'\hat{e}_p',r'\hat{c}_{\mathbf p}'),(r'\exp[i(',r'\exp[\ii('))
edit(144,(r'\hbar^3\tag{34.10}',r'\hbar^3\rho\tag{34.10}'),(r'\mathcal{V}',r'\hat V'),('p_e','p_c'))
edit(145,('p_e','p_c'),(r'\mathbf{p} - \mathbf{p}_e',r'p=p_c'),('{2q}',r'{2\rho}'),(r'3\pi q',r'3\pi\rho'),('-i(2',r'-\ii(2'))
addgraph(1071,'decay-pair','35.1')
addgraph(1084,'decay-dyson','35.4')
addgraph(1091,'decay-series')
addgraph(1093,'decay-vertex')
edit(147,(r'\dd (P)','d(P)'),('iG',r'\ii G'))
edit(148,("q'_e",r"q'_\rho"))
line(1142,lambda s:s.replace(r'\mathbf{p}',r'\bm{\rho}'))

edit(149,(r'\bm{\rho}_c',r'\mathbf p_c'))
for n in [96,97,98,102,103,118]:
 pages[n]=re.sub(r'(?<![a-zA-Z\\])e\^\{',r'\\e^{',pages[n]).replace('{eV}',r'{\e V}')
save()
