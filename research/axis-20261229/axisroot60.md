# 单前缀时确定其余分支的首值

## G3426a　对无穷轴像另作一次提升

现在回到 [G3138](../projection-gap-20261228/quotientchart57.md) 的单前缀且 $W=3$，$n\ge1$，允许所有 $r$。选 $\mathcal B$ 为无穷轴像，$T$ 为其轴参数，$h=3$，由 [G3143](../projection-gap-20261228/primitiveaxis57.md) 已知本原。记 $F(H,u),G(H,u)$ 为 [G3140](../projection-gap-20261228/rootcover57.md) 的目标，平移不影响下文。此后 $s=1/x$，G3417 的终式变量另用局部符号表示。取参数
$$
               F(T,0)=c_U z^{3p},\qquad T=z+O(1).
$$
沿用 [G3141](../projection-gap-20261228/firstaxisphase57.md) 和 G3406b 的 $Y_0$，取 $A=Y_0/(Y_0(0)N)$。首个原函数的推导也适用于 $n=1$，仅需 $3\nmid n$、$N$ 无重根和 $2n/3<e=2R-1$。于是
$$
        A(0)=1,\quad\deg A=e-n,\qquad
        NA'+\tfrac13N'A=\kappa u^{e-1},\quad\kappa\ne0 .
$$
记 $D(u)=N(u)A(u)^3$。本组 $D(u)$ 与前面二次位移多项式不同。有
$$
       \deg D=3e-2n=2m-3=\ell,\qquad
               D'=3\kappa u^{e-1}A^2 .                      \tag{3426}
$$
故 $D-1$ 在零处恰为 $e$ 重，另外 $\ell-e$ 个根互异，且皆非零并避开 $N A=0$。

## G3426b　首个不同次幂给出的解

在每个这样的非零根 $u_i$ 附近，先反解 $F(H,u)=c_U z^{3p}$，选 $H=\lambda(u)z+O(1)$ 其中 $\lambda^3=N^{-1}$、$\lambda(u_i)=A(u_i)$。这是合法的单根解。比较 $G(H,u)-G(T,0)$，高于 $z^{2-3p}$ 的系数全消失。事实上由 [G3141](../projection-gap-20261228/firstaxisphase57.md)，这些系数为常数且非零时下标被三整除，所以不受所取三次根影响。

在 $z^{2-3p}$ 处，除去同一个非零常数，剩余方程是
$$
               \lambda^2 N A-1=A/\lambda-1=0.
$$
其三次幂比较即 $D=1$，并且在 $u_i$ 是单根。故由隐函数定理有一个 $u=u_i+O(1/z)$ 的解。
