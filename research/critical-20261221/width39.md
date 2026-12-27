# 截面存在时的缺项

## G1186a　以截面为原点

暂设存在 $H\in\mathbb C[t]$，使 $\deg H\le h,\ H(b)=\beta_b$。于是 $D=LH$。以 $y=z-H(t)$ 重写开根
$$
                 Z=\sum_{j\ge0}R_j(t)y^{B-j},\qquad
                              \deg R_j\le jh .
$$
首两项 $R_0=1,\ R_1=BH$ 来自中心化。在每个 $b$，特化为 $y^k(y+B\beta_b)$，故 $F\mid R_j$ 对全部 $j\ge2$ 成立。因此
$$
     R_j=0\ (2\le j<u),\qquad R_u=\lambda F,\qquad
          R_{u+1}=F T,\qquad \lambda\in\mathbb C,\quad\deg T\le h .
                                                               \tag{1186}
$$
$u=2$ 时中间的空区间不产生方程。

## G1186b　重根组更窄时

若 $\delta>1/u$，则 $T=0$。固定 $b$，在 G1163 取 $\lambda$ 指数为 $1/q$、另一指数为零。由于 $H(t)-\beta_b$ 至少一阶，重根组改用 $H$ 为中心仍有同样宽度。普通组开根模 $F^2$ 只有一个首一的一次多项式，重根组从降次 $u$ 起系数的阶至少为二，因 $u\delta>1$。两者相乘，模 $F^2$ 的降次至多 $u$。故 $F^2\mid R_{u+1}$，而 $(u+1)h<2M$，即得结论。

就 G889b 而言，$\delta>1/u$ 恰是 $r>0$。在 $\delta=1/u$ 时，降 $u$ 次的重根组系数可以只有一阶，此时要保留 $T$。
