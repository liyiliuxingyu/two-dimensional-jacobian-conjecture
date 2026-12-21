# 一次插值的两个推论

## G913a　推广截面排除

若 $(u-2)h>2$，则 (912b) 的右端必须恒为零。因 $(L_1/L_0)^2=D_2$，有 $H=L_1/L_0$ 是次数至多 $h$ 的多项式且 $H(b)=\beta_b$。由 G908
$$
       \boxed{\quad A=1\ \Longrightarrow\
       u=2,\ h\ge2\quad\text{或}\quad
       (u,h)=(3,1),(3,2),(4,1) .\quad}                        \tag{913}
$$
其中 $u=2,h=1$ 已在 G908 消去。若 $H$ 存在，还有
$$
                H^u=L_0 F'+aF,\qquad F\mid H^k-\gamma L_0
                                                               \tag{913a}
$$
对某个常数 $a$ 成立，第一式只用了次数上界 $M$。这些都是必要条件。这里始终假设 G905，不能用 (913) 限制只有一个高重底值的情形。

## G913b　两个无权幂和

记 $d_0=\ell-1$。对 $0\le i\le M-2$，拉格朗日插值给 $\sum b^i/F'(b)=0$。同理用 (912) 有
$$
 \begin{aligned}
      \sum_{b\in\Gamma} b^i\beta_b^{d_0}&=0
                                      &&(0\le i\le M-2),\\
      \sum_{b\in\Gamma} b^i\beta_b^{2d_0+u}&=0
                                      &&(0\le i\le M-3).
 \end{aligned}                                                \tag{913b}
$$
第二行正是 $\sum b^i L_0(b)/F'(b)=0$ 乘以 $\gamma^2$。若知道 $L_0$ 恒定，上界可增至 $M-2$。仅用 $D_2,D_3$ 的插值，不能在小 $M$ 时随意加上这一条件。
