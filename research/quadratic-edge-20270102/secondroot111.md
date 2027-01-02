# 回到第二张图的参数

## G7561a　中心移动的二次项

写 $b'=[z^{k-2}]Z_*$，撇号在 $b'$ 上指第二个常数，在 $h'$ 上仍指求导。对 $k=3$ 有 $b'=0$。从 [G7546](returnp111.md)、[G7553](fixadditive111.md) 得
$$
 \begin{aligned}
 p&=q+b/z+b'/z^2+O(z^{-3}),\\
 \pi&=q+\frac{b-\kappa q}z+
       \frac{b'-\kappa b+kr\epsilon^2 q/2}{z^2}+O(z^{-3}).
 \end{aligned}
$$
在 $\zeta h(\pi)$ 中乘开 $\zeta=z+\epsilon$，有一个来自 $\epsilon$ 与 $\pi-q$ 首项的乘积。它同时改变 $b$ 和 $q$ 的系数。

## G7561b　合并实际目标与模型

由上式与 [G7560](secondtail111.md)，
$$
 \begin{aligned}
 [z^{-1}]Y={}&
 \big(b'-(r-1)\epsilon b+r(r-1)\epsilon^2 q/2\big)h'\\
 &+\tfrac12(b-\kappa q)^2 h''
       +\lambda(2h/L-q h')+\rho\,(R h'-hR'/L)/q .
 \end{aligned}
$$
此式右边全部在 $q$ 处取值。最后两项只需代 $p=q$，因为原先已经带有 $z^{-1}$。对每个固定的 $z$ 次数，$h(p)$ 的泰勒展开只涉及有限次导数，$p$ 到 $q$ 的代换因此在所用形式级数里成立。
