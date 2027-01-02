# 由截面得到常数行列式的多项式版本

## G7376a　全导数与偏导数

设原雅可比行列式为 $c_*\ne0$。因 $y=h^{-3}(t-S_0)$，换元后行列式为 $c_* h^{-3}$。沿 [G7375](squarepole109.md) 的截面，$\widetilde G_x(x,L)+L'\widetilde G_t(x,L)=0$，故
$$
 \begin{aligned}
     (A/h)'(M/h)
         &=(\widetilde F_x+L'\widetilde F_t)\widetilde G_t\\
         &=\widetilde F_x\widetilde G_t-\widetilde F_t\widetilde G_x
           =c_*h^{-3}.
 \end{aligned}
$$
因此 $(A'h-Ah')M=c_*$。在 $\mathbb C[x]$ 中非零常数的因子都是非零常数，得到
$$
                             A'h-Ah'=c_1\ne0 .
$$

## G7376b　不用留数检查

对上式求导得 $A''h-Ah''=0$。在 $h$ 的任一根 $c$，先由原式知 $A(c)\ne0$。再看导数式，必有 $h''(c)=0$。由于 $R\ge2$、根互异及特征零，$h''$ 非零且次数为 $R-2$，矛盾。

这个微分步骤也可用于 [G7313](../local-quotients-20270102/allresidues108.md) 的任意根数式。它直接给可形式化的多项式命题，只要已经得到常数 $c_1$ 即不再需要有理函数的局部展开。
