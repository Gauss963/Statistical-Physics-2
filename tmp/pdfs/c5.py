from base import *
line(1092,lambda s:s.replace(r"\mathbf{r}'",r'\mathbf{r}^{\prime}').replace(r'\begin{cases}',r'\begin{aligned}&\left\{').replace(r'\\ \left',r'\\ &\left').replace(r'\end{cases}',r'\end{aligned}\right\}').replace(r'\delta(\mathbf{r})',r"\delta(\mathbf{r}-\mathbf{r}^{\prime})"))

edit(163,(r'\hat{a}_{\mathbf{p},\mathbf{e}}^+',r'\hat a_{\mathbf p\alpha},\ \hat a_{\mathbf p\alpha}^+'),(r'\sigma_1 \cdot \sigma_2',r'\bm\sigma_1\cdot\bm\sigma_2'))
edit(164,('and --- refer','and $-$ refer'),(r'_{-\mathbf{p}}',r'_{\mathbf{p}-}'),(r' - \hat{a}_{-\mathbf{p},-} - \hat{a}',r' \hat{a}_{-\mathbf{p},-} \hat{a}'))
line(41,r'\[\hat B_{\mathbf p}=u_p^2\hat b_{-\mathbf p,-}\hat b_{\mathbf p+}-v_p^2\hat b_{\mathbf p+}^+\hat b_{-\mathbf p,-}^++v_pu_p(\hat b_{-\mathbf p,-}\hat b_{-\mathbf p,-}^+-\hat b_{\mathbf p+}^+\hat b_{\mathbf p+}).\]')
edit(165,(r'\dot{H}',r'\hat{H}'),(r'- b_{-\mathbf{p}-}^+ b_{\mathbf{p}+}',r'+ b_{-\mathbf{p},-} b_{\mathbf{p}+}'),(r'b_{-\mathbf{p}-}',r'b_{-\mathbf{p},-}'),(" B_{",r" \hat B_{"))
for n in [164,165]:
 pages[n]=re.sub(r'(?<!hat )\bb_\{',r'\\hat b_{',pages[n])
edit(166,('e^{s/T}',r'\e^{\varepsilon/T}'),(r'\bar{\epsilon}',r'\tilde{\epsilon}'),('(2/e)^{1/3}',r'(2/\e)^{7/8}'),('gv_F',r'g\nu_F'),('|v_F| |','v_F |'))
edit(167,('where $v_F',r'where $\nu_F'),(r'$v \dd',r'$\nu \dd'),('p_z',r'\mathbf p\alpha'),('p_+',r'\mathbf p+'),('p_-',r'\mathbf p-'))
edit(168,(r'as $v_F \rightarrow',r'as $\nu_F \rightarrow'))
a,b=pages[169].split(r'\fn{To expand')
b,rest=b.split('} calculated')
rest,short=rest.split('\n\n For large')
body,cont=pages[170].split('integrated by parts, giving')
pages[169]=a+r'\fn{For large'+short.strip('\n')+'} calculated'+rest.replace("to give","to result").replace('give\n',r'give\fn{To expand'+b+' integrated by parts, giving'+cont.strip('\n')+'}\n').replace("to result","to give")
pages[170]=body
edit(169,(r'\sqrt{(x^2 + u^2)[\exp\sqrt{(x^2 + u^2)} + 1]}',r'\sqrt{x^2 + u^2}[\exp\sqrt{x^2 + u^2} + 1]'))
edit(170,(r'\sqrt{2mp_F \Delta_0^{5/2}}',r'\sqrt{2}mp_F \Delta_0^{5/2}'))

edit(165,(r'\hat \hat B',r'\hat B'))

edit(171,(r'd\Delta_0',r'\dd\Delta_0'))
edit(172,(r'{d\Delta_0',r'{\dd\Delta_0'),(r'\int_0^A',r'\int_0^\Delta'),(r'\dd e}',r'\dd \varepsilon}'))
edit(176,(r'\Psi',r'\hat{\Psi}'))
for n in [176,177,180]:
 edit(n,(r'\frac{\Delta}{2m}',r'\frac{\nabla^2}{2m}'))
edit(178,(r'\int_{-\infty}^{\infty} \int_',r'\int \int_'))
addgraph(317,'cooper-system','41.23')
line(329,lambda s:s.split(r'\\')[0]+r'\\'+s.split(r'\\')[1].replace(r'\hat{\Psi}',r'\widehat{\overline{\Psi}}'))
for n in range(175,183):
 pages[n]=pages[n].replace(r'\mathcal{E}',r'\Xi').replace(r'\mathcal{Q}',r'\mathscr{G}').replace(r'\mathcal{F}',r'\mathscr{F}').replace(r'\bar{\mathscr{F}}',r'\overline{\mathscr{F}}')
for n in range(163,183):
 s=re.sub(r'(?<![a-zA-Z\\])i(?=[GF]|g\\|\\Xi|\\Sigma|\\zeta| n_p|t\$)',r'\\ii ',pages[n])
 pages[n]=re.sub(r'(?<![a-zA-Z\\])e\^',r'\\e^',s)


def relocate(n,start,target):
 s=pages[n]
 i=s.index(r'\fn{'+start)
 j=i+4
 d=1
 while d:
  d+=(s[j]=='{')-(s[j]=='}')
  j+=1
 assert s.count(target)==1
 pages[n]=(s[:i]+s[j:]).replace(target,target+s[i:j])
edit(181,(r'\[Q(',r'\[\mathscr G('),('^{-as}', '^{-ax}'))
relocate(182,'This, incidentally',r'instead of $\bar{\epsilon} \sim \mu$.')
relocate(182,'The ratio','less well satisfied.')
edit(182,(r'\bar{\epsilon}',r'\tilde{\epsilon}'))
edit(183,(r'\mathcal{E}',r'\Xi'),(r'\e^{i\Phi}',r'\e^{\ii\Phi}'))
edit(184,(r'\hat{\Psi}\hat{\Psi}^+',r'\hat{\Psi}\hat{\Psi}^{\prime+}'),('= iF(',r'= \ii F('))
edit(185,(r'curl curl $',r'$\nabla\times\nabla\times '),(r'curl $',r'$\nabla\times '),(r'\Delta \mathbf{B}',r'\nabla^2\mathbf{B}'),(' e^{-',r' \e^{-'))
line(478,lambda s:s.replace(r'\Phi',r'\mathfrak H'))
line(483,r'\[\mathbf M=-R^5\mathfrak H/30\delta^2.\]')
edit(188,(r'\ii \phi',r'\ii \Phi'),(r'\[j_s',r'\[\mathbf j_s'),(r'\hat{\mathcal{U}}',r'\hat{\Psi}'),(r'-i\Xi',r'-\ii\Xi'),(r'i\alpha',r'\ii\alpha'))
edit(189,('p_p','p_F'))
edit(190,(r'i\Phi',r'\ii\Phi'))
for n in range(184,191):
 pages[n]=re.sub(r'(?<![a-zA-Z\\])ie(?=\\|\})',r'\\ii e',pages[n])


pages[192],foot=pages[192].split('face between different metals')
edit(191,('inter-}','interface between different metals'+foot.strip()+'}'),(r'\alpha \psi',r'a\psi'),(r'\dd f;',r'\dd \mathbf f;'),(r'\mathbf{j}_*',r'\mathbf{j}_s'),(r'2ieA',r'2\ii e\mathbf A'),(r'2ie}',r'2\ii e}'),(r'{ie\hbar',r'{\ii e\hbar'))
edit(192,(r'\mathbf{B}_r',r'\mathbf{B}_t'),(r'\kappa',r'\varkappa'))
edit(193,(r'\sqrt{2(|e|/\hbar c)}',r'\sqrt{2}(|e|/\hbar c)'),('B_z(y)','B_x(y)'),(r'\varphi',r'\psi'))
line(599,r'\[B(y)=\mathfrak H\,\frac{\cosh(y\theta/\delta)}{\cosh(d\theta/2\delta)}\approx\mathfrak H\left[1+\frac{y^2-(\tfrac12 d)^2}{2\delta^2}-\theta^2\right],\]')
edit(194,(r'where $\psi$ is the external',r'where $\mathfrak H$ is the external'),(r'\frac{\psi}{\psi} y',r'\mathfrak H y'),('A_s(y)','A_z(y)'),(r'\bar{j}^2',r'\overline{j^2}'),(r'c^2 \dd^2 \theta^4 \psi^2',r'c^2 d^2 \theta^4 \mathfrak H^2'),(r'\frac{\psi d}',r'\frac{\mathfrak H d}'),("H_c'","H_c^f"),('H_s','H_c'),(r'as $\psi$ increases',r'as $\mathfrak H$ increases'))


edit(195,(r'curl $',r'$\nabla\times '))
edit(196,(r'H_c B \pi a^2',r'H_c B'))
edit(197,(r'2/x^2',r'2/\kappa^2'),(r'\frac{2}{x^2}',r'\frac{2}{\kappa^2}'))
edit(198,(r'3\sqrt{2\pi\kappa}',r'3\sqrt{2}\pi\kappa'))
edit(199,(r'\hat{\phi}',r'\mathfrak H'),(r'\sqrt{2\kappa x}',r'\sqrt{2}\kappa x'),(r'\sqrt{2\kappa}',r'\sqrt{2}\kappa'),(r'_{ett}',r'_{\mathrm{eff}}'),('H_0','H_c'),(' e^{',r' \e^{'))
edit(200,(r'\phi',r'\mathfrak H'))
for n in range(192,201):pages[n]=pages[n].replace(r'\varkappa',r'\kappa')


edit(201,(r'\check{\phi}',r'\mathfrak H'),(r'\sqrt{2xH_c}',r'\sqrt{2}\kappa H_c'))
edit(203,(r'\tilde{\phi}',r'\mathfrak H'),(' r^2 =',r' \overline{r^2} ='),(r'H_s^{\text{ph}}',r'H_c^{\mathrm{sph}}'),(r'\sqrt{20H_s\delta/R}',r'\sqrt{20}H_c\delta/R'),(r'ie\hbar',r'\ii e\hbar'))
edit(204,(r'\hat{\mathbf{F}}',r'\tilde F'),(r'\hat{\mathbf{s}}',r'\mathfrak H'),(r'\hat{\zeta}',r'\mathfrak H'),(r'curl $',r'$\nabla\times '),(r'\int \mathbf{B} \,',r'\int B \,'))
edit(205,('i. e.','i.e.'))
edit(206,(r'\text{\nabla\times  \nabla\times  } \mathbf{B}',r'\nabla\times(\nabla\times\mathbf B)'),(r'\Delta \mathbf{B}',r'\nabla^2\mathbf B'),(r'{2\pi r \delta^2}',r'{2\pi\delta^2}'),(r'\mathbf{l} \cdot \nabla\times  \mathbf{B}',r'\mathbf l\cdot(\nabla\times\mathbf B)'))
edit(208,(r'\sqrt{2\kappa}',r'\sqrt{2}\kappa'))
for i in [878,879]:
 line(i,lambda s:s.replace(r'\xi',r'\mathfrak H'))
edit(209,(r'\mathbf{B} \times \nabla\times  \mathbf{B}',r'\mathbf B\times(\nabla\times\mathbf B)'),(r'\cdot \nabla\times  \nabla\times  \mathbf{B}',r'\cdot(\nabla\times(\nabla\times\mathbf B))'))
edit(210,(r'F_{\text{tms}}',r'F_{\mathrm{fils}}'),(r'\vec{B}',r'\bar B'),(r'\mathfrak{S}',r'\mathfrak H'),(r'\sqrt{3}\dd^2',r'\sqrt{3}d^2'),('H_{e1}','H_{c1}'),(r'\sqrt{3}\dd \delta',r'\sqrt{3}\pi\delta'),(r'\sqrt{(2\pi)\delta^2}',r'\sqrt{2\pi}\delta^2'),(r'a^{\delta/2}',r'a^{5/2}'),(r'\[f = f_*',r'\[\tilde f = \tilde f_s'),('potential $f$',r'potential $\tilde f$'),('$f(a)$',r'$\tilde f(a)$'),('\nhe term','\nthe term'),(r'd\bar B',r'\dd\bar B'),(r'd\mathfrak H',r'\dd\mathfrak H'))
pages[210]=re.sub(r'\\times \\nabla\\times  (\\mathbf\{B\}(?:_[12])?)',r'\\times (\\nabla\\times \1)',pages[210])
for n in range(199,211):
 pages[n]=re.sub(r'(?<![a-zA-Z\\])e\^(\{[-+])',r'\\e^\1',pages[n])


edit(211,(r'\check{S}',r'\mathfrak H'),(' D\\psi',r' \mathcal D\psi'))
edit(212,(r'\hat{\mathbf{y}}',r'\mathfrak H'),(r'\hat{y}',r'\mathfrak H'),("ic''",r"\ii c''"))
edit(213,(r'\tilde{\phi}',r'\mathfrak H'))
edit(214,('T_e','T_c'),('any possible $p_s','any possible $p_x'),('p_s','p_z'),(r'm\,\dd^2',r'md^2'))
pages[214]=re.sub(r'\\S(?!\{)',r'\\mathfrak H',pages[214])
edit(215,('2ie}',r'2\ii e}'))
edit(216,(r'ie\hbar',r'\ii e\hbar'),(r'2i\mu',r'2\ii\mu'),(r'to zero as $T_c \rightarrow T$',r'to zero as $T_c-T$'))
edit(218,('$QM$',r'\emph{QM}'))

edit(220,(r"\delta(\mathbf{r}-\mathbf{r}^{\prime})",r'\delta(\mathbf{r})'),(r'\hat{\Pi}',r'\overline{\hat{\Psi}}'),(r'\sigma.\mathbf',r'\bm\sigma\cdot\mathbf'),(r'\bar{\mathcal{E}}',r'\Xi'),(r'\bar{\mathcal{F}}',r'\overline{\mathscr{F}}'),(r'\Xi =$',r'\Xi$'))
pages[220]=pages[220].replace('Q',r'\mathscr{G}')
edit(221,(r'\mathcal{E}',r'\Xi'),(r'\frac{\Delta}{2m}',r'\frac{\nabla^2}{2m}'),(r'\mathcal{F}',r'\mathscr{F}'))
edit(222,(r'f(\zeta,',r'f(\zeta_s,'),(r'g(\zeta,',r'g(\zeta_s,'),(r'\text{pg}',r'\mathbf{p}g'),(r'p_{\perp} i p_{\perp} k',r'p_{\perp i} p_{\perp k}'),(r'\hat{\Psi}^M',r'\overline{\hat{\Psi}}^M'))
pages[222]=re.sub(r'(?<!hat\{)\\Psi',r'\\hat{\\Psi}',pages[222]).replace(r'\mathbf{j} =',r'\hat{\mathbf{j}} =').replace(r'operator $\mathbf{j}',r'operator $\hat{\mathbf{j}}')
for n in [220,221,222]:
 pages[n]=re.sub(r'(?<![a-zA-Z])i(?=e|\\zeta)',r'\\ii ',pages[n]).replace(r'\mathcal{Q}',r'\mathscr{G}')

edit(223,(r'i\zeta_s',r'\ii \zeta_s'),(r'\[Q(\mathbf{k}) = \frac{3',r'\[\left.\begin{aligned}Q(\mathbf{k}) &= \frac{3'),(r', \quad \left. \begin{aligned} \zeta_s',r',\\ \zeta_s'))
edit(224,(r'\xi_s^2',r'\zeta_s^2'),(r'external field $\mathbf{j}',r'external field $\mathfrak H'),(r"equation curl $\mathbf{B} = -\Delta",r'equation $\nabla\times\mathbf{B} = -\nabla^2'),(r'4\pi \mathbf{j}(x)',r'4\pi j(x)'))
line(1184,lambda s:s.replace(r'\frac{1}{2}',r'\xi_0'))
edit(225,(r'\frac{1}{2}',r'\mathfrak H'),(' ik ',r' \ii k '))
edit(226,(r'\delta_p',r'\delta_P'))

addgraph(1247,'cooper-vertex')
addgraph(1256,'cooper-ladder','54.2')
addgraph(1260,'cooper-integral','54.3')
edit(228,(r'\varkappa',r'\kappa'))
edit(230,(r'i\zeta',r'\ii \zeta'),('Q_{',r'\mathscr{G}_{'),(' Q^{',r' \mathscr{G}^{'))
edit(231,(r'\mathcal{Q}',r'\mathscr{G}'),(r'\mathbf{q} = p_F','q = p_F'),(r'\eta_i \approx \bar{\varepsilon}_i',r'\eta_l \approx \tilde{\varepsilon}_l'))
edit(232,('a_i','a_l'),('}_i$','}_l$'),('a_l II',r'a_l \Pi'),('| v_F',r'|\nu_F'))
for n in [230,231,232]:
 pages[n]=pages[n].replace(r'\mathcal{U}',r'\mathscr{T}')
save()
