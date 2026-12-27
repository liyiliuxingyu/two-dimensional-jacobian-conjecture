# 退化值与 Hamilton 导数

## G243a　任一退化值都强迫首项消失

本章取带处处无零正合二形式 $\omega$ 的光滑复仿射面。设有满的仿射直线纤维化 $t:X\to\mathbb A^1$。取一般纤维坐标 $y$ 使 $\omega=dt\wedge dy$。对 $P\in\mathcal O(X)$，记纤维次数为 $n$，最高次系数为 $p_n(t)$。这与 $y$ 的平移无关。

由 $dH\wedge dG=\{H,G\}\omega$ 定义括号，$D_H G=\{H,G\}$。有 $D_t=\partial_y$。因此 $p_n(t)=D_t^n P/n!$ 是 $X$ 上的正则函数，且只依赖 $t$。由于每个底值都被取到，$p_n$ 是多项式。若 $b$ 是任一退化值，则
$$
                          \operatorname{ord}_b p_n\ge n .     \tag{243}
$$
证明时把 $b$ 放在零，改用 $z=t y$，则 $\omega=(dt/t)\wedge dz$。G239a–b 的论证只用底的函数域与该值的邻域。若有一重数大于一的分量，用它的两张图，否则选不同的两条重一分量。由 G239c 的插值，$P$ 关于 $z$ 的最高次系数 $p_n(t)t^{-n}$ 在零点正则。得 (243)。这也给出对 G242c 在 $e=2$ 时的另一种核对。

若有 $r$ 个退化值，则 $\deg p_n\ge rn$。当 $n>0$ 及 $r>0$ 时，这个不等式只涉及一个多项式。没有要求 $P$ 与其他函数组成 Keller 对。

## G243b　两个不同的仿射底投影强迫平面

**命题。** 在本章假设下，若曲面不同构于仿射平面，则到仿射直线的仿射直线纤维化至多一族，相差的仅是底的仿射一次变换。

若 $t$ 无退化值，G238a 的局部平凡性及仿射直线底给出平面。否则取另一条这样的纤维化 $g$。若 $g$ 在 $t$ 的一般纤维上为常数，则 $g\in\mathbb C(t)\cap\mathcal O(X)=\mathbb C[t]$。一般 $g$ 纤维的不可约性给出一次。以下取 $g$ 与 $t$ 独立。记 $n$ 为 $g$ 对 $y$ 的次数，同为 $t$ 在一般 $g$ 纤维上的次数，这是因为两者都等于
$$
                     [\,\mathbb C(X):\mathbb C(t,g)\,].
$$
在 $g$ 的一般纤维上取坐标 $w$ 使 $\omega=dg\wedge dw$。将各正则函数视为 $\mathbb C(g)[w]$ 中的多项式，则
$$
       \deg_w D_t H\le \deg_w H+n-1,
       \qquad D_t H=t_g H_w-t_w H_g .
$$
从 $\deg_w g=0$ 出发连续应用 $n$ 次，设 $g$ 的 $y^n$ 系数为 $p_n$，便有
$$
            n\deg p_n=\deg_w (n!p_n(t))\le n(n-1).
$$
与 (243) 矛盾。这一论证不需要曲面分类。作为对照，两个独立投影给出两个核不同的局部幂零导数，且典范丛平凡，故也落在 [Daigle 定理 3.2](https://arxiv.org/pdf/0705.0334#page=6) 的范围内。

特别地，结合 G241a，在本卷考虑的非平面中间开曲面上，每个自同构都在唯一的仿射底上诱导仿射一次变换。这里说的是 $X$ 的正则自同构，不是原源平面上的任意双有理变换。

## G243c　容许任意极点的同一计算

令 $L$ 为 $\mathbb C(X)$ 的一个几何除子赋值，可在任一光滑双有理模型上取。记 $\rho(H)=-\operatorname{ord}_L H$ 为带符号的极阶，$c=-\operatorname{ord}_L\omega$。非零函数的微分按一法向、一切向计算，在每个外积项中只损失一次法向阶。于是
$$
      \rho(D_{t-b}H)\le\rho(t-b)+\rho(H)+1-c
$$
对任意常数 $b$ 成立，零函数按极阶负无穷处理。若 $P$ 的一般纤维次数 $n>0$，从 $P$ 起用 $D_{t-b}=D_t$ 恰 $n$ 次，得
$$
       \rho(p_n(t))\le\rho(P)+n(\rho(t-b)+1-c).              \tag{243a}
$$
记 $d=\deg p_n,\ a_b=\operatorname{ord}_b p_n$。两个重要的情形分别为
$$
 \begin{aligned}
  \rho(t)=q>0&\quad\Longrightarrow\quad
       \rho(P)\ge n(c-1)+(d-n)q,\\
  \rho(t-b)=-q<0&\quad\Longrightarrow\quad
       \rho(P)\ge n(c-1)-(a_b-n)q .
 \end{aligned}                                              \tag{243b}
$$
在 $c\le1$ 处不能据第一式和 $d\ge n$ 就排除 $t$ 有极点。后文在分歧轴上正要保留这一情形。
