from base import *
edit(11,(r'\lead{At} TEMPERATURES',r'\lead{At temperatures}'))
line(18,r'\[\frac{N}{V}=\frac{2\cdot4\pi p_F^3}{3(2\pi\hbar)^3}=\frac{p_F^3}{3\pi^2\hbar^3};\tag{1.1}\]')
edit(13,(r'\int n e \dd',r'\int n\varepsilon\,\dd'),(r'\hat{s}.',r'\hat{\mathbf{s}}\cdot '),(r'\hat{s}',r'\hat{\mathbf{s}}'))
edit(14,(r'\hat{s}, ',r'\hat{\mathbf{s}}\cdot '),('[e^{',r'[\e^{'))
edit(15,('[e^{',r'[\e^{'))
edit(16,(r']_p - p_F',r']_{p=p_F}'))
save()
