from base import *
tail=pages[39].split(r'\fn{cal time')[1].split('chapter.}')[0]
edit(38,('recipro-}','reciprocal time'+tail+'chapter.}'),('f^i(t)',r'\hat f(t)'),('$f$',r'$\hat f$'),('} f ',r'} \hat f '))
pages[39]=pages[39].replace(r'\fn{cal time'+tail+'chapter.}','')
pages[39]=movenote(pages[39],'remains.','The term').replace(r'\Psi',r'\hat{\Psi}').replace("The term 'Hamiltonian'",'The term '+chr(96)+'Hamiltonian'+"'")
edit(40,(r'\hat{\Psi}_\alpha^+(\mathbf{r})',r'\hat{\psi}_\alpha^+(\mathbf{r})'),(r'\hat{\mathcal{V}}',r'\hat V'),('Here and and','Here and'))
save()
