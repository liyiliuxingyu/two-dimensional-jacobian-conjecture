# 最早的非零幂和不可能恰在最后一项

## G1850a　独立的一元输入

先脱离曲面。取 [G1839](../critical-axis-20261223/criterion46.md) 的方程
$$
       F G'-\theta F'G=(m\theta-l)t^{D-1},\qquad
               D=m+l\ \text{为奇数},\quad s<m\le2s .
$$
$F,G$ 的常数项为一，次数为 $m,l$，最高系数乘积为 $-1$。要求同一 $\theta$ 的不同两组解满足 $F_+\equiv F_-\pmod{t^{s+1}}$。假定允许的参数有无限多个。

按 [G1809](../critical-axis-20261223/compact46.md)、G1810、G1813、[G1819–1820](../critical-axis-20261223/polygon46.md)，在 $\theta=-1$ 的极限中有
$$
 \begin{gathered}
 D=gh,\qquad s<g\le m,\qquad
 E_+=C_0\sqcup a\mu_g,\quad E_-=C_0\sqcup b\mu_g,\quad
                   a,b\in\mu_D,\quad a^g\ne b^g .
 \end{gathered}
$$
以下设 $g<m$ 并令 $R=m-g$。则 $0<R<s$。记 $S_j=\sum_{\xi\in C_0}\xi^j$。由 [G1821](../critical-axis-20261223/common46.md)，
$$
     \sum_{u=1}^{h-1}(a^{gu}-b^{gu})S_{n-gu}
          \left(\frac1{gu}+\frac1{D+n-gu}\right)=0,\quad
                                    1\le n\le s .             \tag{1850}
$$

## G1850b　正多边形的例外

若 $S_j=0$ 对所有 $1\le j\le R/2$ 成立，按 G1821b 的单位圆反演，必有 $C_0=z\mu_R$，其中 $z\in\mu_D,\ R\mid D$。下面排除这一种情况，故首个非零幂和的下标 $\nu$ 必满足 $2\nu\le R$。
