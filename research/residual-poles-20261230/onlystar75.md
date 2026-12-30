# 单支撑的两个指数

## G4641a　把总次数分成两组

以下设恰有一条支撑 $f$，平面曲线的补全直线记为 $C=\iota B$。此时 $f^\iota=D_0/f$，$\mathcal J=C_0 f^e$，$e>0$，$C_0,D_0\ne0$。取 [G4299](../quartic-support-20261230/normalcontact71.md) 的 $b=u+\psi(x)$、首指数 $\alpha$、分母 $h$、匹配根数 $t$，记 $n=\deg_b f$。先设 $n\ge2$。对合端给 $\rho(f)=-n$，于是 $h\ge2,\ t\ge1$。

由 [G4308](../quartic-support-20261230/nearest71.md)，接触阶最小的根必属于星点，故星点处的首指数就是 $\alpha$。记 $d$ 为 $x$ 在星点的极阶，$L=n-d$。星点轨道中恰有 $d/h$ 个匹配根。由 G4640，其余 $L$ 个根如存在都有相同的首指数 $\lambda$，因为 [G4292](../quartic-support-20261230/punctures71.md) 保证所有有限缺点都在这一条 $B$ 上。

## G4641b　何时所有匹配根都在星点

当 $L>0$ 且 $\lambda\ne\alpha$，所有匹配根都在星点，故 $d=ht$。此时
$$
       d\alpha+L\lambda=\deg_x f(x,0)\ge0,\qquad
       (d-t)\alpha+L\max(\alpha,\lambda)<t .
$$
第一式由根乘积，第二式由 [G4299](../quartic-support-20261230/normalcontact71.md)。当 $\lambda=\alpha$ 时，$h$ 同时整除 $d,L$，从而 $h\mid n$。这一分支不宜直接套用 $d=ht$。
