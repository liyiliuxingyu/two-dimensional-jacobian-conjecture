# 低重根与极轴的两种情形

## G697a　在变化图的导数处读出所有低重根

以 $P_t$ 表示 $[y^{B_t}]H$，与 $\lambda^{B_t}$ 只差非零常数。由 G245a 在 (696) 对 $z$ 求导，
$$
         d'(z)^{B_t}=\frac{(-1/N)^{B_t}\tau'(z)^{B_t}}
                                  {\lambda(\tau(z))^{B_t}} . \tag{697}
$$
若 $\rho=0$，则 $\tau$ 不能在有限点取 $\gamma$，其余有限底值的原像都单纯，$d'$ 无极点，故 $P_t$ 只有根 $\gamma$。而 $d'$ 的零点只能在 $z=0$。当 $h=1$ 时 $\tau$ 是一次变换，$\rho$ 任意，结论类似，唯一零点在 $\tau$ 的极点。由 G695–696，无真轴能在 $\gamma,\infty$ 之外。此时
$$
   \lambda^{B_t}\propto(t-\gamma)^{B_t+sg},\quad
                  d'(z)\propto(z^h-\rho)^{(s-1)/h} .          \tag{697a}
$$
后一个幂在 $\rho=0$ 时指 $z^{s-1}$。

若 $\rho\ne0,\ h>1$，则唯一可能的另一根为 $b'=\tau(0)$。它必为根，否则 $d'$ 在零点有 $h-1$ 阶零点，按 G696 必有真轴在 $b'$。但 $X^\circ$ 在该处由 G243a 是重一的直线丛，$P_t(b')\ne0$ 时已占满 $B_t$ 次，按 (663a) 没有额外真轴。这里在直线丛上取与体积形式相容的坐标，与一般 $y$ 的差只依赖于底。

## G697b　确切的重数

在后一种情形置 $a=h\operatorname{ord}_{b'}P_t/B_t$，它是正整数，因为 $\lambda^h$ 有理。由 (697) 得 $d'$ 在零点阶 $h-1-a$。它非负且 $a<h$，故由 G246d 必有真轴落在该底值，零阶必须正。G245a 的 $R$ 有至少两个根，记 $\ell_R=\deg R$。于是
$$
 \begin{gathered}
   1\le a\le h-2,\qquad
            \ell_R=1+(s+a)/h\ge3,\qquad \gcd(a,h)=1,\\
   d'(z)\propto z^{h-1-a}(z^h-\rho)^{\ell_R-2},\\
   K_\infty=B_t,\quad R_\infty=1,\quad
          \lambda_\infty=\ell_R-2,\qquad
           \sum_{t(D_i)=b'}\lambda_i K_i=g(h-1-a) .
 \end{gathered}                                                \tag{697b}
$$
这里 $R_\infty$ 是极轴的极阶。各个极根为单根，在 $d'$ 中重数 $\ell_R-2$，极轴结论也见 G246c。互素性由 $s\equiv-a\bmod h$ 和 (694) 得出。以上没有从单一的 $P_t$ 根反推 $R$ 必为一次。
