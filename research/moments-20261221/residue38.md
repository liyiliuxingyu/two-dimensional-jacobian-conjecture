# 留数分解及各自的阶

## G1108a　主项和误差

记 $I=s\mathcal L=[z^{-1}]G(s^{-n}\prod_i f_i)$。在 G1106–1107 的坐标中
$$
 \begin{aligned}
          I&=\sum_i t_i\big(\Phi_i(b_i)+R_i\big),\\
          R_i&\in (t_i,\ \{t_j^2:j\ne i\}),\qquad
          \partial_{b_j}R_i\in(t_j^2)\quad(j\ne i).           \tag{1108}
 \end{aligned}
$$
这里 $R_i$ 先作 $t_1,\ldots,t_l$ 的形式幂级数，系数对 $x_i$ 在选定分支上正则，对各 $b_i$ 为多项式，再代入 (1106)。中心变化也保留这些误差界，因为 $t_i$ 的中心导数仍是 $t_i$ 的倍数。

## G1108b　先按有理函数拆开

对 $G(X)$ 中的每个 $X^\gamma$，$r\gamma$ 为正整数。因 $n_j\gamma$ 是整数，在 $z=\infty$ 的首一分支把
$$
       f_j^\gamma=(z-x_j)^{n_j\gamma}
         \left(1+\sum_{a=2}^{n_j}
              b_{j,n_j-a}\frac{t_j^a}{(z-x_j)^a}\right)^\gamma
$$
按各 $t_j$ 展开后，每项对 $z$ 都是有理函数，有限极点只能是各 $x_j$。无穷展开的一次负幂系数等于所有有限点的一次负幂系数之和，这是部分分式分解。系数在无穷处只能由 $t$ 总次数 $n\gamma+1$ 的项贡献，故左边无需无限求和。右边在每一给定总次数也只有有限项。
