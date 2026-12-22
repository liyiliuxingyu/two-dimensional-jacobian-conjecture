# 第一次下降的通用恒等式

## G1791a　任意两个次数

暂令 $p>q>1,\ S=p+q$。设一端有
$$
         U=P s^q+B_1 s^{q-1}+\cdots,\qquad
         V=Q s^p+T s^{p-1}+\cdots ,
$$
且雅可比的最高两层系数为 $\kappa\ne0,0$。这里所有首式和次式均是 $x$ 的多项式。读出
$$
 \begin{aligned}
         pP'Q-qP Q'&=\kappa,\\
   pB_1'Q+(p-1)P'T-(q-1)B_1Q'-qP T'&=0 .
 \end{aligned}
$$
第一式使矩阵的逆也有多项式系数。定义
$$
           \phi=(pQ B_1-qP T)/\kappa,\qquad
           g=(P'T-Q'B_1)/\kappa .
$$
则 $B_1=P'\phi+qPg,\ T=Q'\phi+pQg$。代入第二式，$\phi$ 的乘数为 $\kappa'=0$，$g'$ 的乘数为零，剩下 $\kappa(\phi'+(S-1)g)=0$。因此
$$
            B_1=P'\phi-\frac q{S-1}P\phi' .                   \tag{1791}
$$

## G1791b　分开共振

若 $P$ 为 $qk$ 次首一且 $\deg B_1=qk+1$，则 $\phi\ne0$。记 $v=\deg\phi$，其首项乘数为 $q(k-v/(S-1))$。因此 $v$ 等于二或 $k(S-1)$。若 $q\mid S-1$，则 $P^{(S-1)/q}$ 在 (1791) 的算子核中。减去它的适当常数倍可消去第二种首项，之后只能有 $v=2$，这里假定 $k(S-1)>2$。

这次只改变一个辅助多项式的代表，保留 $P,B_1$。若希望仍从一对目标得到这个代表，也可在该端对 $V$ 加上 $U^{(p-1)/q}$ 的常数倍。
