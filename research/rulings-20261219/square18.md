# 四重根时的两个平方行列式系统

## G261a　限于短边指数五

G258 至 G260 在 $B=5$ 时仅余非零组为一个四重根。现在改用 $a,b$ 表示下表固定的小整数。置 $s=4r+1$，$r\ge1$。两种次数为
$$
 \begin{array}{c|cc|cc|c}
     &p&q&a&b&a-2b\\ \hline
     {\rm I}&7r+2&4r+1&7&4&-1\\
     {\rm II}&8r+2&3r+1&8&3&2
 \end{array}                                                 \tag{261}
$$
第二种须 $r$ 偶，否则 $p,q$ 不互素。两行的 $s$ 都是 G258b 的终点分母，分别为 $q$ 和 $p/2$。以下给出只涉及一元多项式的必要条件，再直接验证充分性。

取复常数 $\alpha,\beta,\gamma,\delta,\eta$，要求
$$
 \begin{gathered}
    \alpha\ne0,\qquad
    \gamma(\beta^2+\alpha\gamma)+2\alpha\beta\delta+\alpha^2\eta=0,\\
    R(L)=\alpha+\beta L+\gamma L^2+\delta L^3+\eta L^4,
    \qquad \Phi(T)=T^5R(1/T).
 \end{gathered}                                               \tag{261a}
$$
取关于 $w$ 的一元多项式 $X_i,Y_j$，
$$
 \begin{aligned}
    X&=\sum_{i=0}^{a} L^i X_i(w),\qquad
    Y=\sum_{j=0}^{b} L^j Y_j(w),\\
    X_a&=w^2,\quad Y_b=w,\quad
    \deg X_0=p,\quad \deg Y_0=q,\\
    \deg X_i&\le p-ri,\qquad
    \deg Y_j\le q-rj .
 \end{aligned}                                                \tag{261b}
$$
要求下列等式对 $0\le k<10$ 成立，撇号指 $w$ 导数，
$$
     \sum_{i+j=k+1}(i X_iY'_j-j X'_iY_j)
             =(a-2b)[L^k](R(L)+L^5w)^2 .                    \tag{261c}
$$
最后施加有限条低阶正则条件。在下列三式中都要求 $T$ 的负幂系数为零，
$$
  \begin{gathered}
    X(1/T,-\Phi(T)),\qquad Y(1/T,-\Phi(T)),\\
                    T^4 X_w(1/T,-\Phi(T)).                  \tag{261d}
  \end{gathered}
$$
因此 (261c) 的十条多项式恒等式之外只需检查有限个低阶系数，不能无条件丢掉第三式。

## G261b　必要性

在 G258c 的 $t,z$ 图中把四重根的中心减去，得到 $T=t-c_1z-c_0$。其余单根为原 $x=0$ 组，故 $c_1\ne0$。由 $d=(1-1/s)/4=r/s$，$T,z$ 的权为 $-r,s$，$U,V$ 的权次数为 $p,q$。两首式对 $T$ 次数为 $4p,4q$，恒等式 (252d) 在此坐标中仍给非零常数的加权外积，亦可由 (258) 直接比较。两个首式模 $s$ 的支撑为零与一，次序由表决定。故各自最低幂分别恰为零或一。具体地，第一行 $U,V$ 的首式在低端分别有 $T z^2,z$，第二行分别有 $z^2,Tz$。

置 $L=1/T,\ w_0=T^4 z$。单项式 $T^i z^k$ 给 $L^{4k-i}w_0^k$，且
$$
                  r(4k-i)+k\le p\quad\text{或}\quad q .
$$
对 $U$，$k\ge2$ 时 $4k-i\le a$，等号只能在 $k=2$。$k<2$ 时 $4k-i\le4<a$。对 $V$，$k\ge1$ 时 $4k-i\le b$，等号只能在 $k=1$。故最高 $L$ 次项分别为常数乘 $L^a w_0^2,L^b w_0$。

在原 $x=0$ 处，
$$
             T=-c_1 z-c_0-\kappa_3/z-\kappa_2/z^2+y/z^4 .
$$
取 $w=w_0-\Phi(T)$，以使其在这条直线上正则。具体地反解 $z$ 并取 $T^4 z$ 的严格正次部分为 $\Phi$。反过来由 $z=\alpha T+\beta+\gamma/T+\delta/T^2+\eta/T^3+w/T^4$ 得
$$
 \begin{aligned}
 T={}&(z-\beta)/\alpha-\gamma/z-(\beta\gamma+\alpha\delta)/z^2\\
     &-\big(\gamma(\beta^2+\alpha\gamma)+2\alpha\beta\delta
                  +\alpha^2\eta\big)/z^3+O(z^{-4}).
 \end{aligned}
$$
所以 (261a) 成立。$w$ 限制到该线是 $y$ 的一次函数，斜率为 $\alpha(-c_1)^4$ 的负值，可由 $w=T^4(z-\alpha T-\cdots)$ 直接求出。

平移仅加入 $L$ 的严格负幂，降低所列加权次数。因 $U,V$ 在原线有界，且 $w$ 在此非常数，变换后的负 $L$ 次项都须消失。原线上的次数为 $p,q$，由此得到 (261b)，吸收两个非零最高系数到目标坐标中。由于
$$
  dU\wedge dV=z^2\,dT\wedge dz
               =-(R(L)+L^5w)^2\,dL\wedge dw ,
$$
缩放后的常数由 $L^{10}$ 项确定，恰为 $a-2b$。余下各次给 (261c)。代回 $T,z$ 图在 $T=0$ 正则给 (261d)。

## G261c　从实际解恢复真实反例

反过来，假设 (261a–d) 都有满足的多项式数据。令
$$
       L=1/T,\qquad w=T^4 z-\Phi(T).
$$
展开 $X,Y$ 的 $z$ 次幂。$[z^j]$ 系数来自 $T^{4j}/j!$ 乘 $w$ 的 $j$ 次导数在 $-\Phi$ 处的值。因 $a\le8,b\le4$，(261d) 正好保证它们是 $T,z$ 多项式。其外积为 $-(a-2b)z^2\,dT\wedge dz$。

再置
$$
             z=x^{-1},\qquad
             T=\frac{z-\beta}{\alpha}-\frac{\gamma}{z}
                        -\frac{\beta\gamma+\alpha\delta}{z^2}
                        +\frac{y}{z^4}.
$$
由 (261a) 及上述反解，$L,w$ 在 $x=0$ 正则。故所得 $X,Y$ 是 $x,y$ 多项式，外积为 $-(a-2b)dx\wedge dy$。在 $z\to0$ 而 $T$ 固定时 $x$ 无界，但两式均有限，故不是固有映射。由 (261b)，$X$ 在 $T,z$ 上的总次数为 $5p$，$T^{5p}$ 项由 $X_0(w)$ 给出且非零，其余 $L$ 正次部分总次严格更低。对 $Y$ 同理。因此归回原平面后顶点恰为 $(20p,5p),(20q,5q)$，支撑在相应矩形内。

这证明在本卷输入下，短边指数五的情形等价于表中两个系统至少一个有解。充分方向只需所列代换和三个负幂检查，既不依赖未决的几何分类，也不需要事先给出解的单值群。目前没有找到这种解。
