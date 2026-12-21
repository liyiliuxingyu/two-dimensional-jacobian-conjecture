# 固定 $S$ 的第一步

## G625a　最后一个非常数系数决定终止情形

按 G624c 反解。固定 $S$ 时
$$
       \partial_w f|_S=-\frac{S^2}{K S_Y}
                     \sim w^{1/m-1}T^{C+1} .
$$
故指数高于 $C+1$ 的系数均为常数。指数 $C+1$ 的系数为非零常数乘 $w^{1/m}$，积分常数因 $C+1\equiv2\bmod m$ 被 G624c 排除。用 (623b) 消去所有指数高于 $C+1$ 且为 $mC$ 的倍数的项。下文仍用 $f,b',W,Q$ 记变换后的变量。此时 (624) 不变，因为 $S$ 不变、外积不变且按 $S$ 平移不改关于 $f$ 的最高次系数。

记新 $f$ 的最高指数为 $E$。由 (624)，固定超越 $w_0$ 后，$w(S,f)-w_0$ 关于 $f$ 的首系数为常数乘 $S^{-2C}$。根的乘积告诉我们 $w(S,0)-w_0$ 的最高 $S$ 指数为 $E-2C$，因为每一个首根都非零。这指数非负，因常数项含独立的 $-w_0$。所以
$$
                            E\ge2C .                         \tag{625}
$$
若 $E=C+1$，则 $C=1$。此时 $f\sim w^{1/m}T^2$，代入 (623)，
$$
       W=\frac{fD(f)^2}{S^2}+b'\frac{D(f)}S\sim w,\qquad
       Q=S/D(f)\sim Y .
$$
第二项的 $T$ 指数为 $-1$。因 $W\in\mathcal R\subset\mathbb C[w,Y]$，有 $W=cw$，$c\ne0$。此外 $Q=c'Y+h(w)$，其中 $c'\ne0$、$h$ 为 Laurent 多项式，这是由 $WQ\in\mathcal R$ 及 $Q$ 的首项得出。至此终止。若 $C=1$，指数高于二的常数项已全部消去，故也必走到这一种终止。

## G625b　其余情形的首面

现 $C>1$。$E$ 是 $m$ 的倍数，不能是 $2C$，也不是 $mC$ 的倍数。令
$$
 E=m j>2C,\qquad e=\gcd(C,j),\quad n=C/e>1,\quad p=j/e .
$$
按 $\rho(S)=mC,\ \rho(f)=E$ 取首部。由根的旋转及 (624)，有 $c\ne0$ 使
$$
 \begin{aligned}
 w_*&\propto S^{-2C}(f^n-c S^p)^{me},\\
 K_*&\propto S^{-2aJ_1}(f^n-c S^p)^{ae}.
 \end{aligned}                                                \tag{625a}
$$
第一式来自 $mC$ 个首根分为 $n$ 个不同值，每个 $me$ 重。减去的 $w_0$ 不影响此式，因首权为正。第二式用 $K$ 整除 $w$ 的幂，二项式在 Laurent 环中既约，且首部保留最高 $f$ 项。最后一点可由带权乘积核对。若 $K$ 的最高 $f$ 项不在首部，则乘上其余因子也不可能在 $w$ 的幂的首部取得最高 $f$ 项。

## G625c　必须恰好差一个单位

代入 $S=\xi^m,\ f=\xi^2\eta$，取权 $(C,E-2C)$。令 $R=\eta^n-c\xi^{mp-2n}$，则
$$
       w_*\propto R^{me},\qquad
       K_*\propto\xi^{2a}R^{ae},\qquad
       S^{-2}dS\wedge df=m\xi^{-2a}d\xi\wedge d\eta .
$$
故 $\partial_Y$ 的最高可能权算子为
$$
       \mathrm{const}\cdot R^{(a+1)e-1}
                  (R_\xi\partial_\eta-R_\eta\partial_\xi).
$$
求导是在扩大的有理函数域内做的。这里只对原函数 $S=\xi^m$ 迭代。若 $mp-2n>1$，两个指数都至少二，缩放并允许将整个导子变号，括号内可使两项系数都正。如 G617b，反复作用永不消失，前面的幂在核中，故每次都取到预期首项。这与 $S$ 关于 $Y$ 为多项式矛盾。因此
$$
      mp-2n=1,\quad E=2C+e,\quad
      e\equiv-2\bmod m,\quad n\equiv a\bmod m .               \tag{625b}
$$
最后两式由 $m\mid E,\ C\equiv1\bmod m$ 得到。特别 $n\ge a$。至此 $e$ 是 $C$ 的真因子。
