# 两个一次因子的有限极点如何配对

## G650a　独立于第三十卷的分型

回到 [G518–528](../relations-20261220/chart27.md) 的中间域
$$
 K=\mathbb C(x,y),\qquad F=\mathbb C(U,V,H),\qquad
 h=[K:F],\qquad n=[F:\mathbb C(U,V)] .
$$
沿用该处的归约、$d=1$ 余式 $H$ 和 $a_0=[F:\mathbb C(U,H)]=2<q$，但取情形 II。也就是 $\mathcal P(U,V,H)=0$ 的最高权部有两个投影次数一的因子，按重数计，允许相同。$\{U,V\}=1$，$p,q$ 互素。写
$$
 \mathcal P(u,v,w)=B(w)v^2+A(u,w)v+C(u,w),\qquad
 A^2-4BC=D E^2,\qquad 2B V+A=E Z .
$$
$D$ 无平方因子，$Z^2=D(U,H)$，$Z$ 是源多项式。这里 $A,B,C,D,E$ 均指关系方程的多项式，不用第三十卷的平面坐标。

每个因子对应 [G522](../relations-20261220/quadratic27.md) 的前两行之一。记 $\epsilon=0$ 的因子数为 $k_0$，令 $I$ 为 $\epsilon=1$ 的因子表，重复因子重复列入。对 $i\in I$ 记
$$
    \delta_i=q m_i-1,\qquad r_i=p/\delta_i\in\mathbb Z_{>0},
         \qquad b_i=m_i r_i .
$$
$\epsilon=0$ 时 $m=1,\delta=q,\ b=(p-1)/q$。由 (526b)、(527)，
$$
                 n-2p=\deg B=\sum_{i\in I} r_i .
$$
在一般 $U=s$ 的完备正规曲线 $Y_s$ 上，$H$ 次数二，$V$ 次数 $n$。将 $V$ 的极点中 $H$ 有限的点称为额外极点。它们共有 $l$ 个，各记为 $P$，令
$$
        \beta_P=H(P),\quad R_P=-\operatorname{ord}_P V,\quad
               d_P=\operatorname{ord}_P(H-\beta_P).
$$
$\beta_P$ 是 $B$ 的根，$d_P\in\{1,2\}$。$H$ 的两个单位极阶合计给 $V$ 的 $2p$ 个极阶，允许合在一个二重极点，见 G526b 的根计数。因此 $\sum_P R_P=\sum_{i\in I}r_i$。

## G650b　判别式的已知限制

由 [G529](../relations-20261220/reduced27.md)、[G536–537](../relations-20261220/paired27.md) 及[常数情形的排除](../relations-20261220/higher27.md)，
$$
 \begin{gathered}
   D_*=\kappa w^\ell(u-X_0 w^q)^j,\qquad
    j=\deg_u D\ge1,\qquad \deg_w D=qj+\ell,\\
         k_0\in\{0,1\},\qquad 1\le l\le 2-k_0,\qquad
                       \ell=2-k_0-l .
 \end{gathered}                                                \tag{650}
$$
这里 $D_*$ 为权 $(q,1)$ 的最高部，$\kappa X_0\ne0$。令 $L(w)=[u^j]D$，则 $L$ 次数为 $\ell$。本章不要求 $D=0$ 无有限奇点，也不要求两个额外极点的 $\beta_P$ 不同。
