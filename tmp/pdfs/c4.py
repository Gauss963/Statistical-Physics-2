from base import *
line(78,r'''\[\left.\begin{aligned}
\ii G^R(X_1,X_2)&=\begin{cases}
 \langle\hat\Psi(X_1)\hat\Psi^+(X_2)-\hat\Psi^+(X_2)\hat\Psi(X_1)\rangle,&t_1>t_2,\\
 0,&t_1<t_2;
\end{cases}\\
\ii G^A(X_1,X_2)&=\begin{cases}
 0,&t_1>t_2,\\
 -\langle\hat\Psi(X_1)\hat\Psi^+(X_2)-\hat\Psi^+(X_2)\hat\Psi(X_1)\rangle,&t_1<t_2.
\end{cases}
\end{aligned}\right\}\tag{36.19}\]''')
line(79,'')

edit(151,(r'\Psi',r'\hat{\Psi}'),(r'- \ii \mathbf',r'- \mathbf'))
edit(153,(r'\dot{\Psi}',r'\hat{\Psi}'))
splitmath(58,r'\times')
edit(157,(r'\tau \Psi_\alpha',r'\tau \hat{\Psi}_\alpha'),(r'\hat{\Psi}_\beta',r'\hat{\tilde{\Psi}}_\beta'),(r'= Q_{\alpha\beta}',r'= Q\delta_{\alpha\beta}'),('Q/T',r'\Omega/T'))
edit(158,(r'\sum_s \int_{-\infty}^{\infty}',r'\sum_{s=-\infty}^{\infty}\int'))
line(156,r'\[\frac NV=\pm T\sum_{s=-\infty}^{\infty}\left[\int Q(\zeta_s,\mathbf p)\,\e^{-\ii\zeta_s\tau}\frac{\dd^3p}{(2\pi)^3}\right]_{\tau\to-0}.\tag{37.15}\]')
edit(159,(r'N_{\rho\alpha\beta}',r'N\rho_{\alpha\beta}'),(r'Q(\zeta,',r'Q(\zeta_s,'),(r'= i\zeta$',r'= i\zeta_s$'),(r'$it$',r'$\ii t$'),(r'\hat{\Psi}_\alpha(\mathbf{r})',r'\hat{\psi}_\alpha(\mathbf{r})'),(r'\mathcal{V}',r'\hat V'))
edit(160,(r'\hat{\Psi}_{0\beta}',r'\hat{\tilde{\Psi}}_{0\beta}'))
edit(161,(r'$\hat{\Psi}^M$, $\hat{\Psi}^M$',r'$\hat{\Psi}^M$, $\hat{\tilde{\Psi}}^M$'))
for n in pages:
 s=pages[n].replace(r'\mathcal{Q}','Q').replace(r'\hat{\tilde{\Psi}}',r'\widehat{\overline{\Psi}}')
 s=re.sub(r'(?<![a-zA-Z\\])Q(?![a-zA-Z])',r'\\mathscr G',s)
 s=re.sub(r'(?<![a-zA-Z\\])i(?=G|\\zeta| \\(?:coth|tanh))',r'\\ii ',s)
 s=re.sub(r'(?<![a-zA-Z\\])e\^',r'\\e^',s)
 pages[n]=s

save()
