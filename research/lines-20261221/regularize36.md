# 三次极项恰好消去

## G941a　有理式的正则部分

写 $\alpha=2(m+1)/3$，由 $G=C-P h^2$，(940) 右侧等于 $\alpha P h^3-zP h-C h$。取
$$
 \begin{aligned}
   B_*&=\phi^3(P')^2/(12P),\\
   F_*&=(\phi^2 M/2-\Lambda\phi^3/6)P'
                      -\phi^3 P''/6+\phi C/2 .
 \end{aligned}
$$
把 $h=M-\phi P'/(2P)$ 代入并用 $\phi'=2mM+\Lambda\phi$，得到
$$
 \begin{aligned}
   \nabla(K_3-B_*)={}&(\alpha M^3-zM)P-M C\\
   &+\big(-(m+1)\phi M^2+z\phi/2\big)P'+(P'/P)F_* .
 \end{aligned}                                                 \tag{941}
$$
这里 $(P')^3/P^2$ 的系数在两项中都是 $-(m+1)\phi^3/12$。令
$$
                H_*=K_3-B_*+F_*/m .
$$
则 $\nabla H_*$ 在一切非零有限点正则。

## G941b　还多出一个零点

若 $P$ 在 $w_0\ne0$ 为零，这个根单纯。在此处，若 $H_*$ 的首项阶为 $j\le0$，则 $\nabla H_*$ 首项阶为 $j-1$，乘子 $j-m\ne0$。故 $H_*$ 在此消失。其余非零有限点没有极点。在原点，$\phi=O(W)$，$P,C$ 至多有单极点，故 $B_*,F_*$ 都正则。再用 G940b 得 $H_*$ 是次数至多 $2m+6$ 的多项式，且 $A\mid H_*$。于是
$$
             H_*/P\in W\mathbb C[W],\qquad \deg(H_*/P)\le4 .
                                                               \tag{941a}
$$
