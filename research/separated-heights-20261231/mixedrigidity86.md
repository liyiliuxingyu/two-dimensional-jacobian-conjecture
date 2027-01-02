# 首项稳定子已稳定整个中心

## G5502a　两重上界同时取等

令 $g=\gcd(R,a)$。G5501 最后一式中，只有保留 $a$ 次项的 $g$ 个旋转能给正贡献，每个至多为 $E-a$。因而
$$
       (R-a)(E-a)\le g(E-a)\le(R-a)(E-a).
$$
第二步用 $g\mid R-a$ 且 $a<R$。于是 $g=R-a$。所有保留首项的旋转都须有 $c_\zeta=E$。由于 $Q$ 在 $E$ 以前截断，这些旋转确实保持 $Q$。故 $G=g$，再分裂不可能。

## G5502b　按整数参数列出全组

取 $n=R/G\ge2,\ t=E-a\ge1$。必要形状为
$$
 \begin{gathered}
       R=nG,\quad a=(n-1)G,\quad E=(n-1)G+t,
            \quad (G,t)=1,\qquad d_0=tD,\\
       L=ED,\qquad m=(E+G)D,\quad \beta=\phi=D,\\
       Q(\rho)=\sum_{\substack{a\le i<E\\G\mid i}}c_i\rho^i,
                              \qquad c_a\ne0 .
 \end{gathered}
$$
互素性来自开根图的 $(E,G)=1$。反向若实际组中仅这两个标记且满足所列形状，由 $L=ED$ 及 $\beta=D$ 得每部分只有一个临界点。整数表自身不保证存在源多项式。
