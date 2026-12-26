# 多个对应点时不能保持源的伸缩

## G1279a　域交刚性

在 $\mathbb C(Z)$ 中有 $K_0$ 的两个共轭扩张 $L_1=\mathbb C(X,Y),L_2=\mathbb C(R,S)$。假定 G1278b 的域条件。若交集严格大于 $K_0$，它包含 $L_1$ 中的 $I_1$ 和 $L_2$ 中的 $I_2$。而 $I_1$ 已在 $L_2$ 内且对 $K_0$ 无真中间域，所以 $I_1=I_2$。对应 $(X,Y)\mapsto(R,S)$ 的同构把 $I_1$ 送到 $I_2$，由 G1278a 在其上只能恒等。又因 $L_1/I_1$ 正规，必有 $L_1=L_2$。所以
$$
           d_Z>1\quad\Longrightarrow\quad
                   L_1\cap L_2=K_0 .                         \tag{1279}
$$
这里不声称线性无交。

## G1279b　射线与多点投影不相容

在 G1270 的假设下，若 G1271 的 $\phi,\psi$ 均为常数 $c,d$，则 $h>0$，否则两个横坐标只依赖 $z$，违反 G1266a。令 $u$ 乘以独立的 $t\ne0$，$z$ 固定。由 (1271a) 有
$$
       F(c+t^{-h}(X-c),t^eY)=F(d+t^{-h}(R-d),t^e S).
$$
每个 $t$ 的 Laurent 系数都在 $L_1\cap L_2$ 内。若 $d_Z>1$，则 (1279) 使第一边两个坐标的全部权齐次分量都在 $K_0$。由 G1276–1277，$F$ 可逆，矛盾。特别在 G1278b 的最小反例中
$$
   \boxed{\quad \text{G1270 的径向假设},\quad E_Z\ne\varnothing
                             \quad\Longrightarrow\quad d_Z=1 .\quad}
                                                               \tag{1279a}
$$
这里最后一步使用 G1272b。
