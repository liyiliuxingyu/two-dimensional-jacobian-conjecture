# 只用最外层片数的上界

## G6120a　先抹去各层分块

令 $B=B_1$。G6116b 的分块平均后再对全部 $B_i$ 片平均，只会降低向量平方，故 G6118a 给
$$
 \begin{aligned}
   \mathcal C
       &\le\frac1{(E-1)H_r}-\sum_i\frac{\mu_i}{B_i-1}\\
       &\le\frac1{(E-1)H_r}-\frac{1/H_r-1/B}{B-1}\\
       &\le\frac1{E-1}-\frac1B .
 \end{aligned}
$$
第二步用 $B_i\le B$，最后一步中右端减左端是
$$
              (1-1/H_r)\left(\frac1{E-1}-\frac1{B-1}\right).
$$
无真分裂时亦取等。若有真分裂，全程取等当且仅当只有一次真分裂且 $H_1=1$。确有两层时 $B_2<B$，而一次且 $H_1=1$ 时保留的块长也是一。

## G6120b　不必知道树型

由 G6069 的亏格公式和 G6118，
$$
 \boxed{\quad \mathcal A
       \le (M-1)\left(\frac{M-2}{E-1}-\frac M B\right)
       \le (M-1)\left(\frac{M-2}{E-1}-\frac M{1+t(E-1)}\right).\quad}
$$
右式只用 $M,E,t$。在 G6117 的左边逐行换上此上界仍是必要条件。仅有一个真节点而 $H_1=H,\ D_1=D$ 时，原来的精确系数为
$$
            \mathcal C=\frac{E-1+HD^2(t-1)}{B(E-1)^2},
                 \qquad B=H(1+tD).
$$
这是在 G6118b 用 $\delta_1=H,\ \mu_1=tD/B$ 的结果。
