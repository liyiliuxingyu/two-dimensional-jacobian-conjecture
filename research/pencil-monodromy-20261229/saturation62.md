# 多项式复合和雅可比中心化子

## G3579a　多项式代数的饱和性

取 G3578 的 $T$。若 $T=R(v)$，$v\in\mathbb C[x,y]$ 且 $R$ 为非常数多项式，则 $v$ 整于 $\mathbb C[P,Q]$。由 G3578 已有 $v\in F$，而多项式环整闭，故
$$
               v\in\mathbb C[P,Q].
$$
特别地，任何目标多项式在拉回后的一元多项式分解都来自目标本身，次数不变。因而在 [Arzhantsev 与 Petravchuk 的术语](https://arxiv.org/abs/math/0608157) 下，$\mathbb C[P,Q]$ 是饱和子代数。这里用该文的定义，结论来自本卷的盘外作用。未将一般饱和子代数等同于相对整闭子代数。

## G3579b　所有多项式中心化子

若 $D\in\mathbb C[x,y]$ 且 $[T,D]=0$，则特征零下 $D$ 在 $\mathbb C(T)$ 上代数。由 G3578 得 $D\in F$。再由 [G3508](../terminal-covers-20261229/pencil61.md) 的互素拉回，$F\cap\mathbb C[x,y]=\mathbb C[P,Q]$。确实把 $D$ 写成目标的既约分式，若分母非常数，拉回后仍有极因子。因此写 $T=T_0(P,Q)$ 时
$$
 \{D\in\mathbb C[x,y]:[T,D]=0\}
    =\{D_0(P,Q):D_0\in\mathbb C[s,z],\ [T_0,D_0]_{s,z}=0\}.
$$
最后用链式法则与非零雅可比。即使右侧对每个 $T$ 均可求出，也不能推出任意源多项式都属于某个这样的中心化子。
