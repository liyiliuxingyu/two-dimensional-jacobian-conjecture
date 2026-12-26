# 由收缩重数读出首一方程

## G541a　先以 $U-c$ 为局部参数

继续使用 G540 的 $w,Y,M,G$ 和 $r_0$。在 $d_0=1$ 时约定 $G=\Gamma$。在 $d_0=2$ 时可调整非零常数，使 $G=F_2,\ \Gamma=(U-c_*)G^2$。我们证明
$$
             V=\sum_{i=0}^{r_0} A_i(U,H,Z)M^i,\qquad
                       A_{r_0}\in\mathbb C^* ,                 \tag{541}
$$
其中各 $A_i$ 为多项式。这比 $V\in\mathbb C[H,Y]$ 另有作用，因为 $M$ 在原源平面到处正则。

在收缩底值 $c$ 对应的一条分量上写 $s=U-c$，$w$ 的 $s^{k_c}$ 首系数为 $f$，仍是非常值函数。若 $d_0=1$，$Y$ 的首项为 $s^{-k_c}2\zeta/f$。若 $d_0=2$，记 $a_c=\lfloor k_c/2\rfloor$，则 $Y$ 的首项为 $s^{-a_c}g$，由 $wY^2=L_1(U-c_*)+wF_3(H)$ 得
$$
  g^2=
       \begin{cases}
         L_1(c-c_*)/f,& c\ne c_*,\\
         L_1/f,&c=c_*,\ k_c>1,\\
         L_1/f+F_3(\beta),&c=c_*,\ k_c=1 .
       \end{cases}                                             \tag{541a}
$$
这里 $F_3=(F_1(H)-F_1(\beta))/w$。最后一行仍给非常值的 $g$，不可丢掉 $F_3(\beta)$。

## G541b　分开的两张图

$d_0=1$ 时，$V\in\mathbb C[w,Y]$，每次将 $wY^2$ 换成 $2\zeta Y+L_1U+F_1(H)$，并用 $wY=Z+\zeta$，可写
$$
                   V=P(U,H,Z)+\sum_{j\ge1}a_j(U)Y^j .
$$
在一般 $U$ 的正号点，$Y$ 有一阶极点，故最大 $j$ 是 $r_0$。对每个 $c$，若有负阶，最低阶项的系数是 $2\zeta/f$ 的非零多项式，不可能消去。故 $\operatorname{ord}_c a_j\ge jk_c$，即 $G^j\mid a_j$。比较 $w^{r_0}V$ 在正号点的值及 (539)，有 $a_{r_0}\propto G^{r_0}$，得到 (541)。

## G541c　两图合在一起

$d_0=2$ 时，从 $2BV=EZ-A$ 先分离出非负幂，写成
$$
  V=P(U,H,Z)+\sum_{i\ge1}a_i(U)w^{-i}
                          +\sum_{j\ge0} b_j(U)Y w^{-j}.
$$
在一般 $U$ 的额外极点，两类极阶分别是 $2i,2j+1$，最大为 $r_0$。沿任一收缩分量，可能出现的最低负阶系数是 $f^{-i}$ 和 $g f^{-j}$ 的常系数线性组合。由 (541a)，$1/f$ 是 $g^2$ 的一次多项式。两族各自次数不同且奇偶分开，不能抵消。故 $\Gamma^i\mid a_i$，$\Gamma^j G\mid b_j$。代入
$$
              \Gamma/w=(M^2-F_3(H)G^2)/L_1,\qquad GY=M
$$
得到至多 $r_0$ 次的公式。在一般 $U$ 的额外点，$w M^2\to L_1\Gamma(U)$。又 $w^{r_0}V^2$ 的极限与 $\Gamma(U)^{r_0}$ 成非零常数比。上式中最高次 $M$ 的系数只依赖 $U$，平方后必为非零常数。于是 (541) 成立。

因此 $M$ 在 $\mathbb C[U,V,H,Z]$ 上整，后者由 G523b 及 $Z^2=D$ 在 $\mathbb C[U,V]$ 上整。
