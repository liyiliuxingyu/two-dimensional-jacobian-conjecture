# 允许行列式再多一个幂因子

## G893a　独立的有理函数引理

沿 G878 的 $U=P w^2+B w+C,\ V=Q w^p+D w^{p-1}+\cdots$，系数是 $X$ 的多项式，$p\ge3$ 为奇数。这里改令
$$
 \begin{gathered}
    J_{X,w}(U,V)=\kappa X^a w^{p+1},\quad
           \kappa\ne0,\quad 1\le a\le m=(p+1)/2,\\
    \operatorname{ord}_0P=1,\quad X\mid B,\quad
    \operatorname{ord}_0 Q=a,\quad \operatorname{ord}_0D\ge a-1 .
 \end{gathered}                                                \tag{893}
$$
仍令 $h=-B/(2P),\ G=C-P h^2$。假设
$$
       \deg P\ge2,\quad h(\infty)\in\mathbb C^*,\qquad
                             G(\infty)\ne\infty .
$$
则 (893) 不可能。这里不要求 $\deg Q$ 取某个指定数。

## G893b　先查 X 等于零

(879) 第一式的右侧换成 $R=\kappa X^a$，第二式仍为零。非零根处 $P,Q$ 各自根单纯且没有公根。在零点，$P$ 也只有单根。令
$$
            \phi_0=(pB Q-2P D)/R,\qquad
               \psi=(P'D-BQ')/R .
$$
由给定零阶 $\phi_0$ 是多项式，暂不对 $\psi$ 作多项式假设。直接微分得
$$
             \phi_0'+a\phi_0/X=-(p+1)\psi,\qquad
                     B=P'\phi_0+2P\psi .                     \tag{893a}
$$
这里多出的 $a\phi_0/X$ 不能丢。
