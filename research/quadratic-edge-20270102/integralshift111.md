# 一个通用的接触阶引理

## G7490a　降到一个线性微分式

在特征零域上，设 $p(0)=0$，$g(0)=1$，$L$ 任意，$m\ge0$。若
$$
                    t^m\mid g p'-L p ,
$$
则 $t^{m+1}\mid p$。若 $p\ne0$ 的最低次为 $j\ge1$，则左边的最低次恰为 $j-1$，系数为 $p_j j$，因为 $Lp$ 从 $j$ 次或更晚开始。故 $j\ge m+1$。

[Lean 源码](ContactGap.lean) 中 $\mathrm{transport}$ 采用归纳。先由 $g(0)=1$ 得 $g$ 与 $t$ 互素，再用低一级整除将问题转为 $t^m\mid p'$，逐项消去 $p$ 的系数。这种证明也处理了 $p=0$。

## G7490b　应用到任意两正整数幂

取 $f(0)=g(0)=1$，$r,s$ 为正整数，令 $p=f^r-g^s$。恒有
$$
               g p'-s g'p=-f^{r-1}(s f g'-r f'g) .
$$
因此若右端括号被 $t^m$ 整除，则 $f^r\equiv g^s\bmod t^{m+1}$。$\mathrm{contactIdentity}$ 和 $\mathrm{contact}$ 分别形式化恒等式与推论。指数的正整数条件用后继数表达，没有在零次处作负指数运算。
