# 把分支乘积变成普通多项式

## G778a　重合的因子只取一次

固定一个满足 (777) 的非终点。写 $H=H_\eta$，置
$$
     g=\gcd(N,\{j\in\mathcal J:j>B\eta\}),\qquad
                      \mathcal C=\mu_N/\mu_g .
$$
这里 $\mu_d$ 指 $d$ 次单位根群。$\mathcal C$ 编号全部不同的 $H(\zeta Y)$。对 $\zeta\ne1$ 记 $j_\zeta$ 为 $H(\zeta Y)-H(Y)$ 的次数，置
$$
       T=\sum_{\zeta\ne1} j_\zeta/B,\qquad
       \mathcal P(U,V)=\prod_{\zeta\in\mathcal C}
                              (UV-H(\zeta Y)).
                                                               \tag{778}
$$
各项与代表选择无关。乘积对 $Y$ 的全部 $N$ 次旋转不变，故属于 $\mathbb C[U,V]$。代入 $W$ 后是普通多项式，非零，因为 $U,V$ 代数独立。

取 (777) 的 $Y$。第一个因子阶为 $s$，其他因子阶恰为 $-\rho j_\zeta/B<s$。因此在母图
$$
                     \operatorname{ord}_f \mathcal P=s-\rho T .
$$
首项是非零常数乘 $LG^T$，其中 $G^T$ 是多项式。下文的上界只需要这个阶。

## G778b　过渡时不展开任何无穷开根

若 $k$ 重根继续分离，设下一图参数为 $s'>s$，$\rho'=\rho-k(s'-s)>0$。在两图都减去下一图的共同截断 $P_0(f)$，再分别代入 $W-P_0=f^s z$、$W-P_0=f^{s'}z'$。前一个图只作平移，极限中把所选 $k$ 重根移到原点。将 $\mathcal P$ 写成 $W-P_0$ 的多项式，记子图上阶为 $b$，首系数关于 $z'$ 的次数为 $D$。取其第 $D$ 项在母图比较，
$$
                    b-D(s'-s)\ \ge\ s-\rho T .               \tag{778a}
$$
它是同一个非零系数乘以两个不同的 $f$ 幂。不同幂次的 $z$ 不会互相消去。这避免了跨越两个半径对同一个开根级数作代入。
