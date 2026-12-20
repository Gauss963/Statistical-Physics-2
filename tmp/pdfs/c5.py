from base import *
line(1092,lambda s:s.replace(r"\mathbf{r}'",r'\mathbf{r}^{\prime}').replace(r'\begin{cases}',r'\begin{aligned}&\left\{').replace(r'\\ \left',r'\\ &\left').replace(r'\end{cases}',r'\end{aligned}\right\}').replace(r'\delta(\mathbf{r})',r"\delta(\mathbf{r}-\mathbf{r}^{\prime})"))
save()
