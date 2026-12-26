# 两个与次数无关的微分方程

## G1687a　只剩一个权

取 $r=1$ 或 $2$，置 $\sigma=2r-3$。在 (1684a) 中令 $c=0$、$b_r=\sigma$，其余 $b_i=0$。因算子个数为奇数，令 $s=t^r$ 后，唯一解 $F=f_r(s)$ 满足
$$
 \begin{gathered}
 E=r s\partial_s,\qquad H=(1-Ef_r)^{-1},\\
             f_r+\sigma(HE)^{2r-1}(sH)=0,\qquad f_r(0)=0 .
 \end{gathered}                                                \tag{1687}
$$
解只有 $s$ 的整次幂由权齐次性即得。这里也可不截断，逐次得到 $\mathbb Z[[s]]$ 中的解。根据 G1685–1686，在相应的精度下，(1687) 给出
$$
     \frac{(c^2\lambda)^{rn}}{c}\,a_{rn}
         \equiv [s^n]f_r,\qquad 1\le rn\le N,\quad rn\ne c .    \tag{1687a}
$$
对 $r=2$ 只求原变量的偶次，正是 G1686b 所需。若右边非零，则左边的 $a_{rn}$ 在特征零中非零，不要求伸缩因子是单位。

## G1687b　模三下的换元

在特征三有 $E^3=E$。写 $f=f_r$，由 $EH=H^2 E^2 f$ 得
$$
 (HE)^3=\{H(EH)^2+H^2 E^2H+H^3\}E=H^4 E .
$$
这里用 $E^2 H=2H^3(E^2 f)^2+H^2Ef$。当 $r=1$，(1687) 化为 $f=sH^3(1-Ef+E^2f)$。当 $r=2$，化为 $f=sH^6(1-Ef-E^2 f)$。故令
$$
                 s=z(1+\sigma z)^{3r}
$$
时两式均以 $f=z$ 为解。确实此时 $E z=r z$、$E^2 z=z$，且 $H^{-1}=1+\sigma z$。唯一性说明这就是原级数模三的复合。
