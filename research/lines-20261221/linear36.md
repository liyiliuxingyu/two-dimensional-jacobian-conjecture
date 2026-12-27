# 二次首系数的平方根满足的方程

## G934a　从有理公式变为线性式

将 (933a) 和 (933) 用于 (932a)。用 $G=C-Ph^2$ 及 $2m M=\phi'-(m+1)\phi/W$ 归并后，
$$
 \begin{aligned}
 G={}&-\frac{\phi^2(P')^2}{4P}+\frac{\phi^2}2 P''
      +\frac{m+1}{2W}\phi^2 P'\\
    &+2m(M^2-a^2/p)P-\frac2p\left(\mathcal D(J)+b\right).
 \end{aligned}                                                 \tag{934}
$$
特别地，含 $\phi\phi' P'$ 的项完全消去。用 $P=s^2$ 得
$$
 \boxed{\begin{aligned}
    \frac{G+2b/p}s&=\phi^2\left(s''+\frac{m+1}W s'\right)+2J s'\\
       &\quad+\left(2m M^2-\frac{2m}p a^2
                      -\frac2p\left(J'-(m+1)J/W\right)\right)s .
 \end{aligned}}                                                \tag{934a}
$$
待定的 $G$ 只在左边。由 (930b)，左边在无穷处是 $O(W^{-m-1})$。右边由 $\phi,J$ 的少数系数和 $a^2$ 给出二阶线性算子。

## G934b　原点给一次项

用 (934) 除以 $P$ 后在原点取值。$G/P\to-a^2$，$M(0)=-e/2$，$WP'/P\to-1$，$W^2P''/P\to2$，$\mathcal D(J)/P\to-j_1/2$。所以
$$
     -a^2=\frac{e^2}4-\frac{2m}p a^2+\frac{j_1}p ,
           \qquad \boxed{\quad j_1=a^2-p e^2/4 .\quad}         \tag{934b}
$$
原点有极点一事至关重要；若将它当成一般有限点，便会遗漏这个系数。
