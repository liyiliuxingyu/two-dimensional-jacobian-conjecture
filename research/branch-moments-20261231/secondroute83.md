# 另从普通曲线计算循环商的判别式

## G5303a　复核的问题

本节脱离前面的多项式次数条件。复核 [G5097](../outer-cycles-20261230/exactdisc81.md) 所用的特征标，并求普通部分全部互逆特征空间的迹配对。只依赖 [G5088](../outer-cycles-20261230/exactquestion81.md) 的有限复映射芽和一般的完全交差商对偶。特别不调用固定第一坐标后的格指标、厚轴配对最高幂系数或曲面判别式的换底公式。

写 $S=\mathbb C[[z,v]]$，群阶为 $j$，函数按代入取权 $(1,-e)$，$(e,j)=1$，$e\ge2$。映射 $(X,Y)$ 不变，行列式为 $z^{e-1}J_0$，$J_0$ 为不变单位。轴上 $X=v^{pm}$，$Y=y(v^p)$，$p=jk$，本原像支的首一方程为 $F(X,Y)=0$，对 $Y$ 次数为 $m$。记
$$
 U=\mathbb C[[t^m]],\quad A=\mathbb C[[t^m,y(t)]],
 \quad O=\mathbb C[[t]],\quad K=\mathbb C((t)),\quad
 \delta=\dim_{\mathbb C}O/A .
$$

## G5303b　区分曲面次数和普通次数

下方有限曲面芽的次数记 $D$，普通片在 $K$ 上的下方秩记 $d=D-ek$。此处 $D$ 专指次数。置 $c=e-1\bmod j$，特征标下标一律模 $j$。写 $\ell(V)$ 为有限维商的复维数，用 $a$ 表示任意特征标。

从 [G381](../ramification-20261220/polar22.md) 的偏导阶和行列式比较得
$$
 F(X,Y)=z^eG,\qquad
 r=\operatorname{ord}_v G(0,v)=p(2\delta-1)+1 .
$$
确实若 $z$ 次为 $b$，则 $\operatorname{Jac}(X,z^bG)$ 的首项是 $-bX_v(0,v)G(0,v)z^{b-1}$。右边 $F_YJ_0z^{e-1}$ 的系数阶为 $p(2\delta+m-1)$，比较即得。$G$ 权为 $-e$，离轴处映射局部同构，故 $G$ 约化。当 $\delta=0$ 时必有 $p=1$ 且 $G$ 是单位，所有普通块都空。
