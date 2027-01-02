# 两个最低权相同

## G3231a　指数的两种排列

设 $\ell_0=\ell_1<\ell_2$。交换 $P,Q$ 及前两项后，平移并取各列最小值为零。因前两项的指数差严格异号，可写成下列两型之一，
$$
 \begin{array}{c|ccc}
               &M_0&M_1&M_2\\ \hline
   \mathrm{I}  &P^u&Q^v&P^a Q^b\\
   \mathrm{II} &P^{r+u}&P^r Q^v&Q^b .
 \end{array}
$$
$up=vq,\ u,v>0$。第一型 $a,b>0$，有 $a/u+b/v>1$。第二型 $r\ge0$，有 $b>v+rv/u$。事实上前两项的最大公因式若用到两列，则第三项为一，已由 G3204 排除。若只用一列，第三项只能用另一列。若最大公因式为一而第三项为纯幂，可取第二型 $r=0$。

## G3231b　第一项与第三项的比值

在第一型，若 $u\alpha\le v\beta$ 且 $(\alpha,\beta)\ge0$ 非零，则 $a\alpha+b\beta>u\alpha$。在第二型，若 $(r+u)\alpha\le r\alpha+v\beta$，同样有 $b\beta>(r+u)\alpha$。所以最低项不可能恰为第零和第二项。两者之间有严格权差，且任一含这两项的组合都只有一个最高权项。

因此 G3230 使 $F_0/F_2$ 化为 $t^k$，$t$ 是经分式线性变换的参数，$k\ge1$。第一型还可交换两轴得 $F_1/F_2$ 也有唯一极点。下文两型都用
$$
       X=M_0/M_2,\quad Y=M_1/M_2,\quad
       1+X t^k+Y G(t)=0,\quad G=F_1/F_2,\quad
       \deg X=\deg Y=-x<0 .                                 \tag{3231}
$$
常数倍可吸收到 $X,Y$ 中。
