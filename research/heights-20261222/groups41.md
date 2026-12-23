# 横向展开中的同余

## G1335a　不同中心

依 [G1234](../critical-20261221/inversion39.md) 固定非零高度 $y$，取 $P=t^a$ 的反演 $x(t,y)\sim t y^{-b/a}$。写
$$
 \begin{gathered}
   \delta=1-b/a,\qquad c=K/(a-b),\\
   Q(x(t,y),y)=\psi(t)+c y^\delta t^{1-a}+O(t^{-a}),\qquad
   \psi(t)=\sum_{j>1-a}h_jt^j .
 \end{gathered}
$$
各 $h_j$ 均为常数。令 $h$ 为 $\mu_a$ 内保持 $\psi$ 的子群阶，$b_0=hb/a,\ L=h-b_0$。由 G1234b，$a/\gcd(a,b)\mid h$，故 $h\ge2$，$b_0,L$ 均为正整数。不同中心为 $q_\nu=\psi(\epsilon_\nu t)$，$\epsilon_\nu$ 遍历 $\mu_a/\mu_h$ 的一套代表，首个取一。

## G1335b　公共整数

令 $M_0=\sum_{\nu\ne1}\deg_t(q_1-q_\nu)$，允许负次数。由单位根作用，换任一中心作第一项不改这个和。所有非零 $h_j$ 的下标都是 $h$ 的倍数，故 $h\mid M_0$。由 [G1244](../critical-20261221/top39.md)
$$
    r=1-a+M_0\equiv1\pmod h,\qquad
    N=\sum_Z n_Z=hr,\qquad m=\sum_Z m_Z=b_0 r .               \tag{1335}
$$
这是因为每个中心有 $h$ 个标号，同组的 $h$ 个标号贡献 $h(1-a)$。$N\ge0$ 与同余已给 $r\ge1$。由 [G1245](../critical-20261221/factors39.md)，所有射线共 $L-1$ 条，且 $L\le D\le b_0r+L$。
