# 相邻两次展开如何传递同一项

## G361a　固定第一目标的首个非常数系数

在 G360 的任一真正分裂处，令 $s=t^D$ 清去分母，$D$ 为正整数。本章 $D$ 暂不表示目标的次数。写
$$
 \begin{aligned}
       x&=c+t^{-D},\qquad y=P(t)+t^R z,\qquad \eta=R-D>0,\\
       U&=t^{-pL}\big(A(z)+O(t)\big),\qquad
       V=t^{-qL}\big(B_1(z)+O(t)\big).
 \end{aligned}                                                \tag{361}
$$
这里 $R,L$ 都是正整数，$L$ 已乘上 $D$。写 $A=c_0 H^p$，$B_1=c_1 H^q$，$H$ 的各根重数即各子组大小。置 $P_0=pL$。取 $H(z)\ne0$ 处的一支 $\theta=U^{-1/P_0}$。反演 $t=\theta A(z)^{1/P_0}+O(\theta^2)$。对固定 $\theta$，
$$
 \left.\partial_z V\right|_U
        =\frac{-D t^{\eta-1}}{\partial_t U}
        =\frac D{P_0}\theta^{P_0+\eta}
                    A(z)^{\eta/P_0}+O(\theta^{P_0+\eta+1}).
                                                               \tag{361a}
$$
故按 $U^{-\lambda}$ 排列，$\lambda<\lambda_*=1+\eta/P_0$ 的全部系数恒定。$\lambda_*$ 处的系数 $C(z)$ 满足
$$
       C'(z)=c_* H(z)^\beta,\qquad
                  \beta=\eta/L,\qquad c_*\ne0 .             \tag{361b}
$$
各系数沿避开根的路径按所选单位根解析延拓。由反演，$C$ 是代数函数，(361b) 给出在任一根沿指定扇形趋近的有限极限。

## G361b　拐角的两个变量

取 $H$ 的一个 $\mu$ 重根 $\alpha$。下一个真正分裂或到达叶子的指数为 $R+j$，$j>0$ 为整数。其间的单根平移写入多项式 $\chi(t)$，$\chi(0)=\alpha$，使子图为 $z=\chi(t)+t^j w$。于是 $L'=L-j\mu\ge0$，$\eta'=\eta+j$。取独立的 $a,b$ 代入
$$
     t=ab,\qquad z=\chi(t)+a^j,\qquad w=b^{-j} .
$$
写 $P_1=pL'$，则
$$
 \begin{aligned}
      U&=a^{-P_1} b^{-P_0}K(a,b),\qquad K(0,0)\ne0,\\
      dU\wedge dV&=Dj\,a^{\eta'-1}b^{\eta-1}\,da\wedge db .
 \end{aligned}                                                \tag{361c}
$$
$K$ 为正则函数。按父图展开没有超过 $P_0$ 的 $b$ 极阶，按子图展开没有超过 $P_1$ 的 $a$ 极阶。两者都是有限 Laurent 展开，因此乘幂后正则。$b=0$ 时 $K(a,0)=a^{-jp\mu} A(\alpha+a^j)$，给出非零常数。外积则由 $dt\wedge dz=-j a^j\, da\wedge db$。这里不能将仅在 $H\ne0$ 处收敛的反演直接代到 $H=0$。

置 $\tilde b=b K^{-1/P_0}$，取和父图相容的单位根。于是 $U=a^{-P_1}\tilde b^{-P_0}$，(361c) 的外积右端只相差单位。写 $V=\sum c_{il} a^i\tilde b^l$，这是两端下界有限的 Laurent 级数。用对数微分逐项比较得
$$
   c_{il}\ne0,\quad P_0 i\ne P_1 l
            \quad\Longrightarrow\quad
               i\ge P_1+\eta',\qquad l\ge P_0+\eta .         \tag{361d}
$$
确实对 $da/a\wedge d\tilde b/\tilde b$ 比较，左端系数是 $(P_0 i-P_1 l)c_{il}$，对应幂次 $i-P_1,l-P_0$。这里保留了两个独立的下界。

## G361c　端点取值

父图在 $a$ 固定时有 $\theta=a^{P_1/P_0}\tilde b$。当 $l<P_0+\eta$，(361d) 只允许对角项 $i=P_1 l/P_0$。当 $l=P_0+\eta$，非对角项的 $a$ 次数在除去 $a^{P_1 l/P_0}$ 后仍严格正，因为
$$
                 \eta'-P_1\eta/P_0>0 .
$$
故截至 $\lambda_*$ 的父图系数在根 $\alpha$ 处取极限，正好是对角项的系数，若没有相应整数对角项则为零。固定 $a$ 求得的展开与固定 $z$ 的展开到此阶相同，因为 $z=\alpha+a^j+O(t)$ 且此前系数全是常数。

若 $P_1>0$，取 $\theta_1=U^{-1/P_1}=a\tilde b^{P_0/P_1}$。在子图对 $\lambda\le\lambda_*$ 展开，必有 $i=\lambda P_1<P_1+\eta'$，又只剩同一对角项。固定 $\tilde b$ 和固定 $w$ 的比较同理，因为子图的首个变系数发生在 $1+\eta'/P_1>\lambda_*$。若 $P_1=0$，直接在 $a=0$ 上有 $U=\tilde b^{-P_0}$，$V$ 为叶子对应的第二个多项式取值，按 $\tilde b$ 展开恰取 $i=0$。重复就传到任意后继叶子。

根的选择可这样逐步作出。在拐角两坐标非零的一个小单连通扇区中选择对数，使 $\theta,\theta_1$ 都由同一个 $\log U$ 给出。$a$ 的 $j$ 次根可按趋近 $\alpha$ 的路径选定。换一个单位根只改变相应 Puiseux 根的选取，不能在比较两端时随意独立地改写父图的系数。由此，对一条连结两个不同根且内部避开其余根的路径，两端各可选择一条后继叶子的目标根，使严格高于 $U^{-\lambda_*}$ 的项相同，且 $U^{-\lambda_*}$ 的系数差恰为 (361b) 沿该路径的积分。
