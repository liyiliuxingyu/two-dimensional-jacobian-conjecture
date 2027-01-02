# 两个相邻次数的比至多为四

## G5847a　将导数比单独提出

沿 G5846 在 $B_S$ 中取 $\Delta(t)=\lambda(K_1)$，它是多项式。置 $\phi=SR'/(RS')$。由 G5818 的平方恒等式，把常数一换为 $S'$，得
$$
 \begin{aligned}
     \Delta(t)&=\frac{H(S')^2 S^2}{R}
                         \mathcal E(S,R,\phi),\\
 \mathcal E(s,y,v)&=\sum_{n\ge0} y^{-n}
           \sum_{i=0}^2\binom2i v^i C_{in}(s)s^{-2-i}.
 \end{aligned}
$$
前三列消去平方恒等式中的三项。$S'$ 不恒零，只在有理函数中提出，$\Delta$ 的多项式性由未拆的 G5845 取得。

## G5847b　首项不可能消失

$S$ 次数 $e$，$R$ 次数 $d$，$\phi\to r=d/e$。由 G5846，第 $n\ge1$ 项的次数至多 $-nd+e\lfloor n/m\rfloor$，严格小于 $-e$ 且趋向负无穷。第零项是
$$
                 c(1-m\phi)^2+O(t^{-e}) .
$$
于是 $\Delta$ 的次数恰为 $4e-d$，非零多项式强迫 $r\le4$。由 $3\nmid r$，只余 $r=2,4$。

以上次数包含 $H$ 的两次。同一个 $\lambda$ 同时作用在展开的所有阶上，未随 $n$ 更换取行。
