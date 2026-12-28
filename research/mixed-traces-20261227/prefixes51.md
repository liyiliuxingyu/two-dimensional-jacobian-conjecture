# 保留先前截断的循环方程

## G2282a　选定截断对应的根

令
$$
           h=\phi/\nu,\qquad
           B(z)=\prod_j(z-\alpha_j)^{M_j/\nu}.
$$
恰好给出 $\psi$ 的根 $b$ 满足 $b^h=C_\psi B(z)$，其中 $C_\psi^\nu=C_0$。确实，在固定一般 $z$ 时转动 $b$ 的 $\phi$ 次单位根作用与绕行 $\mathcal T$ 对应，严格较早系数的稳定子恰为 $\mu_h$。故选定的 $h$ 个根给同一个 $b^h$。随 $z$ 延拓时，$b^h/B(z)$ 只能取离散值而 $\psi$ 不变，故常数在整个补集一样。这个步骤没有先要求 $b^\phi=C_0L$ 不可约。

## G2282b　有理系数的微分方程

记 $a_0=-q\gamma/(g\phi)\ne0$。与 [G450](../layers-20261220/actual24.md) 同样地，存在一个与相位无关的有理函数 $F$，使
$$
 \begin{aligned}
        W&=\psi+\xi^d a_0 b^d F(z)+O(\xi^{d+1}),\\
        F'+D(L'/L)F&=1 .
 \end{aligned}                                                 \tag{2282}
$$
具体地，$U=Y^{-g\phi}(C_0 L)^g$ 乘以系数在 $\mathbb C(z)$ 的近一单位。反演 $Y$ 时以 $\xi b$ 为变量，系数仍在该域。代入 $SV=\xi^{-g\phi}V$ 提取 $\xi^d$，得到 $b^{g\phi+d}$ 乘有理函数，$S\Psi$ 在正阶没有贡献。这就给出同一个 $F$。最后对 $z$ 保持 $S$ 固定求导，用 (2166) 及 $b'/b=L'/(\phi L)$ 得微分式。
