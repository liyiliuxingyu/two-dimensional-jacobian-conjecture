# 最深一层的两个旋转稳定子

## G6799a　轴参数与像参数同步

沿 G6797，记 $m_0=b a_0/d$，$\gcd(b,m_0)=1$。对合成旋转
$$
           (t,Y)\longmapsto(\eta t,\zeta Y\eta^{-h}),
                   \qquad \eta^r=1,\quad\zeta^e=1 ,
$$
像支的本原参数 $\xi$ 乘 $\zeta^l$。因为 $X_*=\xi^d$，诱导变换只可能乘单位根，再在 $t=0$ 上比较 $\xi(Y)$ 的首项即可。

某一最深支被保持等价于存在 $\theta$ 使
$$
                 \theta^b=\eta,\qquad
                 \theta^{m_0}=\zeta^l,\qquad
                 \theta^{b\kappa}=\zeta\eta^{-h}.
$$
必要性由 $\sigma$ 参数的首系数给出。充分性则由 G6797 首解的唯一解析提升。第三式由前两式推出，因为 $b\kappa=(d+n)m_0-bh$ 且 $l(d+n)\equiv1\bmod e$。

## G6799b　精确轨道长度

前两式可解当且仅当 $\eta^{m_0}=\zeta^{lb}$，由 $\gcd(b,m_0)=1$ 和 Bézout 等式。又 $e,r$ 互素且 $\gcd(l,e)=1$，故两边都必须是一。因此最深支的两个稳定子阶为
$$
                 j=\gcd(r,m_0),\qquad f=\gcd(e,b).
$$
这给出整除
$$
                     (r/j)(e/f)\ \mid\ g b_*/b .
$$
只按 $\mu_r$ 取商，最深支有 $j g b_*/(r b)$ 条。它们在原平面的 $x$ 极阶为 $rb/j$，到像参数的次数为 $m_0/j$。不同轨道给不同的端，仍可能同属一条全局分量。
