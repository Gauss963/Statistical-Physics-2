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

save()
