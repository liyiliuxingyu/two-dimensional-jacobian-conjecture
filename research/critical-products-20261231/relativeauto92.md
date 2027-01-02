# 反解整条递推

## G6012a　先把两变量视作独立

固定不动的变量记为 $x$，把 G6010 中 $Z_1,Z_2$ 暂作独立变量。每步
$$
            (Z_{i-1},Z_i)\longmapsto
                    (Z_i,P_i(x,Z_i)-a_i Z_{i-1})
$$
在 $\mathbb C[x]$ 上是多项式自同构，行列式为 $a_i$。反解后令 $Z_{\ell+1}=0,\ Z_\ell=t$，记所得 $Z_1,Z_2$ 为 $B(x,t),S(x,t)$。其余各 $Z_i$ 也变为多项式。由正向表达式
$$
                       \mathbb C[x,B,S]=\mathbb C[x,t].
$$
这是独立变量 $x,t$ 上的等式。沿原曲线才另加关系 $K(x,B)-S=0$。

## G6012b　反向归纳给首项

取 $x,t$ 权分别为 $qd,m$。从 $Z_\ell=t$ 反推，每次最高项来自 $Z_i^{e_i}$，后面的 $Z_{i+1}$ 权严格较低或为零多项式。故
$$
      B=\beta t^d+\text{低权项},\qquad
      S=\sigma t^f+\text{低权项},\qquad f=d_3=d/e_2 ,
$$
两个首系数都非零。$K$ 的最高权部是 $x^m-\lambda Y^q$，见 [G5877](../cubic-minors-20261231/baseverify90.md)，故 $K(x,B)-S$ 关于 $x$ 首一且次数为 $m$。它在 $x=X(u), t=G_\ell(X,Y)$ 上消失。由本原性、$Y=B(X,t)$ 和 $\deg_u t=m$，这是 $X$ 对 $t$ 的最小方程。
