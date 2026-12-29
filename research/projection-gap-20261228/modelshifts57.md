# 每条负标记的二阶系数都受到限制

## G3136a　平移不可为零

取 $N$ 的根 $\lambda$。在相应的负标记，由 G3051，
$$
             g=\lambda^{-1}+c_\lambda x+O(x^3) .
$$
其中没有 $x^2$ 项，因为 $y$ 没有 $x^{-1}$ 项。若 $c_\lambda=0$，取整条 $g=\lambda^{-1}$，它在 $x\to0$ 时位于这一有界盘内。两个目标作为 $s=1/x$ 的多项式，在 $s\to\infty$ 都有界，故都恒定。这与 $s\ne0$ 时的非零行列式矛盾。因此 $c_\lambda\ne0$，包括原线的 $c_\lambda=-\beta$。

在 $v=0$ 上，取 $u=\lambda+A v+B' v^2+O(v^3)$。代入
$$
            u^{R-1}(1-u/\lambda)=c_\lambda v+O(v^3)
$$
得到 $A\ne0,\ B'=-(R-1)A^2/\lambda$。代入 $wv^3=H$ 的前两阶，得
$$
         N'A+C=0,\qquad N' B'+\tfrac12 N''A^2+C'A+D=0
$$
其中所有系数均在 $\lambda$ 处求值。

## G3136b　一条同余替代所有二阶条件

由于 $N$ 无重根且各根非零，上述条件等价于
$$
 \begin{gathered}
     \gcd(N,C)=1,\\
      uN''C^2-2u C'C N'+2u D(N')^2-2(R-1)C^2 N'
                              \equiv0\pmod N .               \tag{3136}
 \end{gathered}
$$
反向由第一式保证 $A$ 非零，可用一次项唯一恢复 $c_\lambda$，第二式保证二次项恰为零。这里没有赋予各根独立取任意二阶修正的自由。
