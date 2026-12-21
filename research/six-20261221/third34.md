# 五次参数的两条普通线

## G820a　回到第三十三卷

取 [G786–788](../rotation-20261221/planes33.md) 中 $B=5$ 的分拆 $(3,1,1)$。沿用那里的 $s,z$，$s=1/x$。重数三的首根为 $a$，在该方向设
$$
               X=z-a s-b,\quad w=s,\quad
               \mu=1/d_*,\quad \Delta=(2-\mu)/3 .
$$
由 G788b 可选常数 $b$，使终点在 $X=w^{-\Delta}\xi$ 上。这里 $d_*=p/2$ 或 $q$ 为 (787) 中的终点分母，$0<\Delta<1$。于是
$$
 \begin{gathered}
    U,V\in\mathbb C[X,w],\qquad
    U_XV_w-U_wV_X=C w^2,\quad C\ne0,\\
    j-\Delta i\le q\mu\quad(X^i w^j\text{ 出现于 }U),\qquad
    j-\Delta i\le p\mu\quad(X^i w^j\text{ 出现于 }V).
 \end{gathered}                                                \tag{820}
$$
同权项以 $\xi^i$ 区分。取等部分在 $X=\xi,w=1$ 处给终点的两个首式，各无重根，次数分别为 $3q,3p$。不是把整个 $U,V$ 直接限制在 $w=1$。

## G820b　普通线所需的四阶精度

另外两个首根 $a_i$ 各给一张 (700) 的普通图。$W=xy=c_2s+c_3s^2+s^3z$，普通纵参数在 $W$ 的 $s^{-1}$ 次开始出现，故
$$
         X=(a_i-a) w+b_{i0}+b_{i1}/w+\cdots
                       + w^{-4} v ,
$$
省略 $w^{-2},w^{-3}$ 两个固定系数。因为 $a_i-a\ne0$，可在 $X=\infty$ 反解，得到 $w=b_i(X)+X^{-4}v'$，$b_i$ 的首项为 $X/(a_i-a)$，两个斜率不同，$v'$ 在极限与 $v$ 相差非退化仿射变换。$U,V$ 在这两张图有界，限制次数为 $q,p$。因而适用 G816 的推广，$r=4,K=3$。
