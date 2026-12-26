# 消去五次式的全部系数

## G288a　只留下两个一元多项式

记 $n=r+1\ge2$，于是 $p=5n-3,\ q=2n-1$。换用常数 $\kappa,\sigma,u$，要求 $\kappa u\ne0$，令 $\pi=\kappa u,\ \gamma=1/u$，而 $a,b$ 为 $z^2-\sigma z+\pi$ 的根。本章 $u$ 是常数。对奇数 $j$ 定义多项式上的线性算子
$$
          \mathcal I_j\left(\sum b_iw^i\right)
                      =\sum\frac{b_i}{j-2i}w^i .
$$
这是 $j-2w\partial_w$ 的逆，亦可用于 Laurent 多项式。

取多项式 $E,G$，下标表示系数。要求
$$
       \deg E=n,\quad E_0=\kappa,\quad E_1=0,\qquad
             \deg G\le2n,\quad G_0=\kappa^2 .
                                                               \tag{288}
$$
定义
$$
 \begin{aligned}
       F&=(2\kappa-E)E^2-8uw^2,\quad D=3E^2-4\kappa E,\\
       A&=\mathcal I_3(4\kappa^2-20\kappa E+15E^2+4\sigma w-5G),\\
       B_2&=D^2+16\pi w^2+24\sigma w(E^2-\kappa E)
                                    +2(2\kappa-3E)F,\\
       C&=\mathcal I_5(B_2-3AG).
 \end{aligned}
$$
单一的多项式恒等式是
$$
      \boxed{\qquad CG=F^2-4\sigma w E F+16\pi w^2 E^2 .\qquad} \tag{288a}
$$
$\deg A\le2n,\ \deg C\le4n$。这里 $A,C$ 是计算所得的多项式，与矩形参数和根数无关。(288)–(288a) 和 (286)–(286a) 的存在性等价。以下分别给出消元及恢复。

## G288b　配方

对 (286) 的 $E$ 置 $h=E/(2w),\ t=L+h$。在 $\mathbb C(w)$ 上写
$$
 \begin{aligned}
      Y&=wt^2+K,\qquad K=Q-wh^2,\qquad
      G=4w^2 K'=4w^2 Q'+E^2-2wEE',\\
      X&=w^2 t^5+c_4t^4+c_3t^3+c_2t^2+c_1t+c_0 .
 \end{aligned}
$$
因为 $dt\wedge dw=dL\wedge dw$，行列式为 $X_t(t^2+K')-2wt X_w$，此处 $X_w$ 固定 $t$。在 $D_a D_b$ 中
$$
     D_a=wt^3+(\kappa-3E/2)t^2+
              \left(a+D/(4w)\right)t+(F-4awE)/(8w^2)
$$
且 $D_b$ 只需换字母。比较 $t^4,t^2,t^0$ 三项得
$$
 \begin{aligned}
      (3-2w\partial_w)(4c_3)
           &=4\kappa^2-20\kappa E+15E^2+4\sigma w-5G,\\
      (5-2w\partial_w)(16w^2c_1)
           &=B_2-3(4c_3)G,\\
                  (16w^2c_1)G&=(F-4awE)(F-4bwE) .
 \end{aligned}
$$
这说明 $A=4c_3,\ C=16w^2c_1$，得到 (288a)。未除以 $G$，所以不需要先验地假设它的有限根单纯。$E_1=0$ 来自 G287c。

## G288c　两个次数不能降

给 $L,w$ 权 $n-1,1$，取 $k=L/w^{n-1}$，将两个首式写作 $w^p A_*(k), w^q B_*(k)$。由最高项可知 $A_*,B_*$ 是五、二次首一多项式。即使不先要求 $X_0,Q$ 足次，(286a) 也给
$$
               qA_*' B_*-p A_* B_*'=k^6 .                  \tag{288b}
$$
若 $B_*(0)=0$ 是单根，以 $j=\operatorname{ord}_0 A_*\le5$，左边的阶为 $j$，因 $qj\ne p$，矛盾。若 $B_*=k^2$，则左侧为 $k(qk A_*'-2p A_*)$，比较各项得 $A_*=k^5$，因为 $q\nmid2p$。若 $B_*(0)\ne0$，(288b) 使 $A_*(0)\ne0$，并给
$$
       A_*/A_*(0)\equiv (B_*/B_*(0))^{p/q}\pmod{k^7} .
$$
因此 $B_*$ 不能没有一次项，否则右侧的六次系数为 $\binom{p/q}3 B_*(0)^{-3}\ne0$。对于本来满足 (286) 的解，$B_*(0)\ne0$，故确有 $\deg E=n$。反向只要保证 $E_n\ne0$，就排除了 $B_*=k^2$，并自动有 $\deg X_0=p,\ \deg Q=q$。
