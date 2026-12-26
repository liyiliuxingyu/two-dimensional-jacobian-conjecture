# 直线纤维化只有一个可能的退化值

## G598a　一个高重根占去绝大部分次数

设 $P_B(t)=[y^B]w$，$A=\deg P_B,\ a_\gamma=\operatorname{ord}_\gamma P_B$。则
$$
     a_\gamma-B\ \ge\ \frac{B(b+2)}{mL}>b+2,\qquad
                A-B\le\sum_{I_\infty} e_i K_i\le b+1+B .
                                                               \tag{598}
$$
第一式用 [G243c](../rulings-20261219/hamilton18.md)，取 $Y=\infty$，此时 $w$ 极阶为零，$\omega$ 极阶为 $b+3$，而 $t-\gamma$ 零阶为 $mL$。严格号由 (596b) 后的 $B>mL$。第二式在 $D_i$ 应用同一估计，得
$$
                       (A-B)R_i\le B e_i .                  \tag{598a}
$$
乘 $K_i$ 求和用 (594)，再由 $R_i\ge1$ 及 (547) 即得。因此 $\gamma$ 之外所有根的重数合计至多 $B-2$。由 G243a，$X^\circ$ 上只有 $t=\gamma$ 可能退化。

## G598b　和两个目标坐标对齐

有
$$
 [y^{qB}]U\propto P_B^q,\qquad
            \deg_y V=pB,\qquad [y^{pB}]V\propto P_B^p .        \tag{598b}
$$
先由 [G245a](../rulings-20261219/moving18.md) 得两首系数的正幂成比例，故 $V$ 也满足 (244)，其纤维次数由 G244d 与 G547b 得 $pB$。由互素性，可写两个首系数为 $\alpha S^q,\alpha' S^p$，$S$ 为多项式。将 $U,V,w$ 代入第二十七卷权为 $(q,p,1)$ 的关系，比较 $y^{qbB}$ 项并除以 $S^{qb}$。得 $P_B/S$ 满足常系数多项式，因 $w^{qb}$ 首项非零，此多项式非零。故 $P_B/S$ 为常数。

于是 G245a 的方程化为
$$
                  R'-\frac{P_B'}{B P_B}R=1 ,
$$
此处 $R(t)$ 是多项式，区别于 (594a) 的整数阶。只有以下两支。

- $R(t)$ 为一次。则 $P_B\propto(t-\gamma)^A$。除 $\gamma,\infty$ 外无真轴。事实上 $X^\circ$ 在其他底值局部为直线丛，$w$ 在此纤维仍为 $B$ 次，(596) 不容额外分量。
- $\ell=\deg R\ge2$。由 [G246c](../rulings-20261219/norm18.md)，$A=\ell B$，$I_\infty$ 只有一条轴，且
$$
              R_i=1,\quad K_i=B,\quad
             \lambda_i=\ell-2\ge1,\quad (\ell-2)B\le b+1 .     \tag{598c}
$$
最后一式用 (547)。在这支上，有限真轴在 $\gamma$ 之外只能落于 $P_B$ 的低重根。G246d 还保证每个低重根至少有一条这样的轴。
