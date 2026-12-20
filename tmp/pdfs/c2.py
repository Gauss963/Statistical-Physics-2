from base import *
tail=pages[39].split(r'\fn{cal time')[1].split('chapter.}')[0]
edit(38,('recipro-}','reciprocal time'+tail+'chapter.}'),('f^i(t)',r'\hat f(t)'),('$f$',r'$\hat f$'),('} f ',r'} \hat f '))
pages[39]=pages[39].replace(r'\fn{cal time'+tail+'chapter.}','')
pages[39]=movenote(pages[39],'remains.','The term').replace(r'\Psi',r'\hat{\Psi}').replace("The term 'Hamiltonian'",'The term '+chr(96)+'Hamiltonian'+"'")
edit(40,(r'\hat{\Psi}_\alpha^+(\mathbf{r})',r'\hat{\psi}_\alpha^+(\mathbf{r})'),(r'\hat{\mathcal{V}}',r'\hat V'),('Here and and','Here and'))
line(424,lambda s:s.replace('4 ← 2',r'$4\leftarrow 2$'))
line(516,r'\[\ii G_{\alpha\beta}^{(0)}(P)[-\ii\Sigma_{\beta\gamma}(P)]\,\ii G_{\gamma\delta}^{(0)}(P) = \ii G^{(0)}(P)\,\Sigma(P)\,G^{(0)}(P)\delta_{\alpha\delta},\tag{14.1}\]')
line(520,r'''\[\qedgraph{dyson-series}\tag{14.3}\]
where the circles denote exact self-energy functions $-\ii\Sigma_{\alpha\beta}$. Each term in this series from the third onwards is a set of diagrams which can be dissected into two, three, \ldots\ parts joined by one continuous line.

If we detach from each term of the series (14.3), from the second onwards, one circle and the line to its right, the remaining series is again the complete function. Thus
\[\qedgraph{dyson}\tag{14.4}\]
Analytically, this is written
\[ G=G^{(0)}+G\Sigma G^{(0)} \tag{14.5}\]
or, dividing by $G^{(0)}G$,
\[\frac{1}{G(P)}=\frac{1}{G^{(0)}(P)}-\Sigma(P).\tag{14.6}\]
We note that the sign of the imaginary part of $\Sigma$ is the same as that of $\Imag G$, and from (8.14)
\[\sgn\Imag\Sigma(\omega,\mathbf p)=-\sgn\omega.\tag{14.7}\]
This follows from (14.6), since the sign of $\Imag G^{-1}$ is the reverse of that of $\Imag G$, and from (9.7) $\Imag[G^{(0)}]^{-1}=0$.

Thus the calculation of $G$ reduces to that of $\Sigma$, which requires the use of a smaller number of diagrams. The number can be still further reduced, since some of the remaining diagrams can be summed at once in a very simple form.

Let us select among all the diagrams that determine $\Sigma$ (with a pair interaction between particles) those which represent various “offshoots” connected to the''')

edit(40,(r'\Delta',r'\nabla^2'))
edit(42,(r'\[F_',r'\[\hat F_'),(r'-2iG',r'-2\ii G'),(r'\int | \int',r'\int \left| \int'),(r'x |^2',r'x \right|^2'))
edit(43,(r't \rightarrow -\infty',r't\to -0'),(r'i \lim',r'\ii \lim'))
edit(44,(r'\mathcal{U}',r'\Psi'),('} i G',r'} \ii G'))
edit(45,(r'\mathbf{p}_m',r'\mathbf{P}_m'),(r'\iint_0^\infty',r'\int\!\int_0^\infty'),(r'\frac{1}{2} (2\pi)^3',r'\tfrac{1}{2}(2\pi)^3'))

edit(45,(r'\left\{ \frac{A_m',r'\left\{\begin{aligned}&\frac{A_m'),(r'+ \frac{B_m',r'\\ &{}+ \frac{B_m'),(r'\right\},\tag{8.7}',r'\end{aligned}\right\},\tag{8.7}'))
edit(46,(' P \\',' \\mathbf P \\'))
edit(49,(r'p_\alpha',r'\mathbf{p}\alpha'),(r'\Psi',r'\hat{\Psi}'),(r'\Delta',r'\nabla^2'),('[-i(',r'[-\ii('))
edit(50,(r'\Delta',r'\nabla^2'),(': .',':'),(r'i0. \operatorname',r'i0\cdot\operatorname'))

edit(53,(r't \rightarrow -\infty',r't\to-0'),(r'2iV',r'2\ii V'),(r"\hat{H}'(0)",r"\hat H^{\prime(0)}"),(r"\hat{H}' = \hat{H}^{(0)}",r"\hat H' = \hat H^{\prime(0)}"))
line(340,lambda s:s.replace(r'\begin',r'\left.\begin').replace(r'\tag',r'\right\}\tag'))
line(373,lambda s:s.replace(r'\[',r'\[\begin{aligned}&').replace(r'= \sum',r'\\ &\quad =\sum').replace(r'\tag',r'\end{aligned}\tag'))
for n in (54,55,56):
 edit(n,(r'\mathcal{V}',r'\hat V'))
 if n<56:edit(n,(r'\Psi',r'\hat{\Psi}'))
edit(54,(r't. \hat V',r't\cdot \hat V'),(r'If $\hat V_0',r'If $V_0'),(r'\int_{t_0}^t \hat V_0(t) \dd t \right\},\]',r'\int_{t_0}^t V_0(t) \dd t \right\},\]'))

line(395,lambda s:s.replace(r'\[',r'\[\begin{aligned}&').replace(r'\rangle \times',r'\\ &\quad{}\times').replace(r'.\]',r'\rangle.\end{aligned}\]'))
edit(57,(r'\mathcal{U}',r'\hat{\Psi}'),(r'\mathcal{V}',r'\hat V'),('- Retaining','Retaining'))
line(407,r'\[\qedgraph{wick-contractions}\]')
edit(58,(r'\hat{\Psi}_4^+\hat{\Psi}_3^+ \rangle U',r'\hat{\Psi}_4^+\hat{\Psi}_4\hat{\Psi}_3 \rangle U'),(r'\hat{\Psi}_2^+\hat{\Psi}_4^+',r'\hat{\Psi}_2^+\hat{\Psi}_4'),(r'\hat{\Psi}_3^+ \rangle,\]',r'\hat{\Psi}_3 \rangle,\]'),(r'\hat{\Psi}_3^+\hat{\Psi}_3^+',r'\hat{\Psi}_3^+\hat{\Psi}_3'),(r'\widehat{\Psi_2^+ \Psi_4^+}',r'\contracted{\Psi_2^+ \Psi_4}'),(r'\widehat',r'\contracted'),(r'\hat{\gamma}',r'\hat V'),(r'in^{(0)}',r'\ii n^{(0)}'))
edit(59,(r'in^{(0)}',r'\ii n^{(0)}'),(r'\emph{Feynman diagrams}',r'\emph{Feynman diagrams}'+'\n'+r'\[\qedgraph{first-coordinate}\tag{13.7}\]'),('continuous lines, e.g.','continuous lines, e.g.\n'+r'\[\qedgraph{disconnected}\]'),(r'\widehat{\Psi_4}\Psi_2^+',r'\contracted{\Psi_4\Psi_2^+}'),(r'\widehat{\Psi^+}\Psi',r'\contracted{\Psi^+\Psi}'))
line(445,lambda s:s.replace('^{(0)}','^{(1)}'))
line(448,lambda s:s.replace('X_4','X_2'))
line(450,lambda s:s.replace(r'\[in',r'\[\begin{aligned}&\ii n').replace(r'\times',r'\\ &\quad{}\times').replace(r'\e^{iP(X_3 - X_4)}',r'\e^{iP(X_3 - X_2)}').replace(r'.\]',r'.\end{aligned}\]'))
edit(60,('iP',r'\ii P'),('iQ',r'\ii Q'))

edit(56,("X'",r'X^{\prime}'))
edit(56,(r'\dots',r'\cdots'),('(-i)',r'(-\ii)'))
edit(56,(r'\begin{aligned}&',r'\begin{gathered}'),(r'\\ &\quad',r'\\ \quad'),(r'\end{aligned}',r'\end{gathered}'))
line(463,lambda s:s.replace(r'\[iG',r'\[\begin{gathered}\ii G').replace('in^',r'\ii n^').replace(r' - \int',r'\\ -\int').replace(r'\gamma\beta}^{(0)}(P_1)',r'\gamma\delta}^{(0)}(P_1)').replace(r'\beta\beta',r'\delta\beta').replace(r'\tag',r'\end{gathered}\tag'))
for l,name,tag in [(464,'first-momentum','13.13'),(486,'second-order','13.14'),(523,'skeleton-density','14.8'),(525,'self-a','14.9'),(527,'self-b','14.10')]:
 line(l,lambda s:s+'\n'+r'\[\qedgraph{'+name+r'}\tag{'+tag+r'}\]')
s=pages[61].split('The integration over')[1].strip()
pages[61]=pages[61].split('The integration over')[0]
edit(60,(r'.\]}',r'.\]'+'\nThe integration over '+s.replace('iP',r'\ii P')+'}'))
edit(61,(r'\problem ',r'\begin{enumerate}[nosep]\item '))
edit(62,(r'\problem ',r'\item '),('vertex in the diagram.','vertex in the diagram.\n'+r'\end{enumerate}'))
line(483,r'\[\qedgraph{closed-contraction}\]')
line(491,lambda s:s.replace('p_',r'\mathbf{p}_'))
line(495,r'\[\qedgraph{paired-contraction}\]')
edit(63,(r'(2\pi)^4',r'(2\pi)^6'),(r'\hat{a}_p',r'\hat{a}_{\mathbf{p}}'),(r'\langle \hat{a}_{\mathbf{p}} ',r'\langle \hat{a}_{\mathbf{p}}\hat{a}_{\mathbf{p}} '))
edit(65,('-in(',r'-\ii n('))

edit(66,(r'\hat{\Psi}_1 \hat{\Psi}_2 ',r'\hat{\Psi}_1^+ \hat{\Psi}_2^+ '),(r'\{i(P',r'\{\ii(P'))
splitmath(565,r'\times')
splitmath(569,r'= (2\pi)')
addgraph(581,'free-pair',replace=True)
edit(67,(r'G_{\beta\delta}',r'G_{\delta\beta}'),(r'G_{\alpha}^{(0)}',r'G_{\delta\alpha}^{(0)}'),(r'-i[',r'-\ii['),(r' - \\ & \quad -',r' \\ & \quad {}-'),(r' + \\ & \quad +',r' \\ & \quad {}+'),(r'i \Gamma',r'\ii \Gamma'))
addgraph(584,'pair-shifts')
addgraph(586,'vertex-first','15.9')
addgraph(590,'vertex-exact','15.10')
edit(68,(r'\langle \delta',r'\langle \hat S'),(r'\[I_',r'\[\Gamma_'),(r'i\Gamma',r'\ii\Gamma'))
addgraph(599,'vertex-second','15.11')
edit(69,(r'\Delta_1',r'\nabla_1^2'),(r'[iP',r'[\ii P'))
line(612,lambda s:s.replace(r'aligned} \delta',r'aligned} &\delta').replace(r'] &=',r'] =').replace(r'(2\pi)^4}.',r'(2\pi)^8}.'))
edit(70,('vertex function of the quasi','vertex function to the quasi'))
addgraph(626,'vacuum-cross')
addgraph(630,'vacuum-ladder','16.1')
edit(71,(r'\gamma\beta,',r'\gamma\delta,'),(r'\beta\beta',r'\beta\delta'))
splitmath(649,r'\times')
for n in range(70,73):edit(n,(r'\Psi',r'\hat{\Psi}'))
edit(72,('_{qu}',r'_{\mathrm{qu}}'))

addgraph(660,'ph-pair','17.2')
addgraph(667,'ph-ladder','17.3')
addgraph(673,'ph-product')
addgraph(675,'ph-equation','17.4')
splitmath(678,r'\times')
edit(74,(r'represent $i\Gamma$',r'represent $\ii\tilde{\Gamma}$'),(r'$i\Gamma$',r'$\ii\Gamma$'))
edit(75,(r'\varphi',r'\omega'))
splitmath(717,r'- i \int')
edit(76,(r'&= \Gamma_{\gamma\delta',r'&= \tilde{\Gamma}_{\gamma\delta'),(r'= \Gamma_{\gamma\delta, \alpha\beta}(P_1, P_2)',r'= \tilde{\Gamma}_{\gamma\delta, \alpha\beta}(P_1, P_2)'),(r'\int \Gamma_{\gamma\zeta',r'\int \tilde{\Gamma}_{\gamma\zeta'),(r'\Gamma^*',r'\tilde{\Gamma}'),(r'\zeta\beta}(Q, P_2)',r'\zeta\beta}^\omega(Q, P_2)'),(r'2\pi i Z',r'2\pi \ii Z'))
edit(77,(r'\mathbf{l}.\mathbf{k}',r'\mathbf{l}\cdot\mathbf{k}'))

save()
