# 第二坐标不需要减去非常数多项式

## G2833a　比较所有更大斜率

在 (2832) 的 Laurent 图，$\deg_z U=pB,\ \deg_z V=qB$。按 G2820 先取 $\widehat V=V-C(U)$ 消去零次系数。置 $L(r),M(r)$ 为 $z=X^r w$ 下 $U,\widehat V$ 的最高 $X$ 指数。记 G2820 的第一条边为 $r=D$，首式为 $H,K$，则 $L(D)=D,\ M(D)=d$，且 $H$ 次数至少二，$K$ 也非常数，否则 (2820) 不可能。

对 $r>D$ 有 $L(r)\ge D+2(r-D)$，$M(r)\ge d$。因此 $L(r)+M(r)>d+r$。外积最高项为零。对任一两者都只有一个最高单项式的开区间，若两个 $w$ 指数分别为 $i,j$，则 $L j=M i$，而 $L'=i,\ M'=j$。故 $M/L$ 由连续性在整段恒等于 $d/D$。取 $r\to\infty$ 得
$$
              \frac dD=\frac{\deg_z\widehat V}{pB}.
$$

## G2833b　排除整数比

若 $d/D=k$ 为整数，则 (2820) 给 $\deg K=k\deg H$。从 $K$ 减去 $H^k$ 的常数倍消去最高项，方程不变。次数已低的非零余式与 $H$ 所成左侧仍有最高次 $\deg H+\deg(\text{余式})-1\ge1$，系数非零，矛盾。零余式也不可能。

若 $C$ 非常数，$\deg_z\widehat V=pB\deg C$，正给出被排除的整数比。因此 $C$ 是常数，且
$$
                  D=pd/q,\qquad \deg H=pm,\quad\deg K=qm
                                                              \tag{2833}
$$
对某个 $m\ge1$。由于 $D>d$，$V$ 的全部非负 $X$ 次系数都在 $\mathbb C$。这次先行的规范化在原矩形对中只用了一次常数平移。
