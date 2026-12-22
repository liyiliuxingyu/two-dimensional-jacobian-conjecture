# 从每一个负指数读出的方程

## G909a　反解的各个系数

沿用 G905–906，保留 $Y_0,Y$ 及 $v_i$。在 $z=\infty$ 置
$$
       I_j=[z^{-1}]\Phi^{(j-1)/N}\quad(j\ge0),\qquad
               I_0=1,\quad I_1=0 .
$$
由 (905a) 逐项开根得到 $I_j\in\mathbb C[t]$，$\deg I_j\le jh$。在 $b$ 处平移 $z=X+\beta_b$，如 (900a) 得
$$
                 I_j(b)=\binom{(j-1)/B}j(B\beta_b)^j .        \tag{909}
$$
因为换元保持微分留数，$[Y_0^{-j}]\partial_{Y_0}z=I_j$。具体地，将 $Y_0^{j-1}\,dz$ 分别按 $z$ 和 $Y_0$ 展开，读出各自的负一次项即可。

## G909b　在固定的开根坐标微分

在 $(t,Y)$ 中，$U=Y^N$，故
$$
      -N Y^{N-1}\partial_t V=\kappa F^{-c}\partial_Y z,\qquad
      v_{1-N-j}'=-\frac{\kappa}N I_j F^{-c+(1-j)/u}.
$$
置 $\nu_j=c-1+(j-1)/u$，$K_j=-N F^{\nu_j}v_{1-N-j}/\kappa$。则
$$
               \boxed{\quad F K_j'-\nu_j F'K_j=I_j,\qquad
                                      K_j\in\mathbb C[t].\quad} \tag{909a}
$$
确实 $V$ 在 $Y_0$ 下展开的系数有理，改到 $Y$ 后补入的 $F$ 幂与 $F^{\nu_j}$ 合并成整幂。若 $K_j$ 有有限极点，在 $F\ne0$ 时导数项阶最低，在 $F=0$ 时因 $\nu_j>0$，极点的首乘子不消去。两者都矛盾。这里 $K_0$ 对应 G245 的原函数，$j\ge2$ 给出另外一族条件。
