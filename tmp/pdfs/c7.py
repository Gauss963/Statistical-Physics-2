from base import *

edit(294,(r'\hat{S}$',r'\hat{\mathbf S}$'),(r'\Sigma ',r'\sum '))
edit(296,(r'\Omega',r'\bm{\Omega}'),(r'\tilde{F}',r'\mathscr F'),('\nhe significance','\nthe significance'))
edit(297,(r'\delta F',r'\delta\mathscr F'),('the z-axis','the $z$-axis'))
edit(298,(r'\delta F',r'\delta\mathscr F'))
edit(299,('M_z^2M_y^2 + M_z^2M_z^2','M_x^2M_y^2 + M_x^2M_z^2'))
for n in [299,302]:
 pages[n]=pages[n].replace(r'\mathbf{v}',r'\bm{\nu}')
for n in [300,301]:
 pages[n]=re.sub(r'\\hat\{S\}(?!_)',r'\\hat{\\mathbf S}',pages[n]).replace(r'2i\beta',r'2\ii\beta')
edit(302,(r'\hat{\mathbf{h}}',r'\hbar'),(r'\hat{\mathbf{g}}',r'\mathfrak H'),('_{an}',r'_{\mathrm{an}}'))
edit(303,(r'\xi \phi',r'\mathfrak H'),(r'\xi =',r'\mathfrak H ='),('M_2','M_z'),('on $M_0$',r'on $\mathbf M_0$'))
edit(304,(r'm_x \mathbf{n}_y - \mathbf{n}_z',r'm_z \mathbf{n}_y - \mathbf{n}_x'))
edit(305,(r'\xi',r'\mathfrak H'),('10^9','10^3'))
pages[305]=pages[305].replace('e^{',r'\e^{').replace('e^x',r'\e^x')
edit(306,('e^x',r'\e^x'))
edit(307,(r'\dot{\phi}',r'\mathfrak H'))
edit(308,(r'\Phi',r'\mathfrak H'),('e^{s/T}',r'\e^{\epsilon/T}'))
edit(309,(r'\Phi',r'\mathfrak H'),(r'\sqrt{\pi M_0 \alpha^{3/2}}',r'\sqrt{\pi} M_0 \alpha^{3/2}'),(r'd_{\mathbf{k}}^*',r'\hat a_{\mathbf{k}}^+'),(r'd_{\mathbf{k}}',r'\hat a_{\mathbf{k}}'),(r'i(\beta',r'\ii(\beta'),(r'e^{\epsilon',r'\e^{\epsilon'))
save()
