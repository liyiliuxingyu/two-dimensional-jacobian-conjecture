# 任意两条特殊分量时的商指数

## G564a　从新平面坐标看 Cartier 倍数

回到 G551a，只假设 $w=0$ 恰有两条分量 $E,E'$，恢复 $m=2a+1,\ b=mr$，不再要求 $m=3$。由 G551 得仅有一条真轴 $D$，$\lambda=e_D-1=l$，$l$ 在混合情形为 $a$，在奇重情形为 $k_E/2$。记 $K=\deg(w|_D)$，则 $lK=mr+1$。G551b 的新平面与 G552a 的矩形归约均适用，因为两处分别用到类群生成与目标像的次数比。仍以 $x,y$ 记新坐标，$R=-\operatorname{ord}_D x$。由 G244d、G248b，
$$
              B=RK,\qquad R< S:=\operatorname{ord}_D y\le R+l .
$$
在 $D$ 上任意循环群阶为 $h$ 的局部图，必有
$$
                            h\mid R,\qquad h\mid S .
$$
确实，$x=0,y=0$ 的两条仿射直线在 $\mathcal Z$ 中已闭，不遇 $D$。因而 $1/x,y$ 在轴点附近正则且只有 $D$ 这一条零支。图上取等变坐标把轴拉直，横向坐标的特征标阶恰为 $h$，因为群在原点外自由。一个不变函数若是横参数 $j$ 次幂乘单位，比较单位的非零常数项就有 $h\mid j$。曲线一般点不分歧，横参数的阶等于底上除子阶。

G548 的节点处有 $h=l$，故 $S=R+l$。在奇重情形，若 $k_*>1$，G549 原点又给 $k_*\mid l$，但 G551a 已得 $\gcd(k_*,l)=1$。因此 $k_*=1$。两种情形统一为
$$
 \begin{gathered}
          l=a,\qquad aK=mr+1,\qquad a\mid r+1,\qquad
           k_E=\nu a,\quad k_{E'}=1,\\
           R=a\rho,\qquad S=R+a,\qquad
          \operatorname{div}_{\mathcal Z}T=a(E-D),
             \qquad \nu=1\text{ 或 }2 .
 \end{gathered}                                                 \tag{564}
$$
其中 $\nu=1$ 指混合，$\nu=2$ 指奇重。新平面上 $T$ 差常数为一个不可约多项式 $P_0$ 的 $a$ 次幂。亦有 $\operatorname{div}_{\mathcal Z}P_0=E-D$。此处 $P_0$ 是新平面中的方程，以下不用它表示前卷的终式参数。

## G564b　保留同一首系数的全部旋转

在 $D$ 一般点以 $x=u^{-R}$ 取横参数。(564) 与体积形式的阶 $a$ 给
$$
             y=c_0 u^{R+a}+u^{R+a+1}v,\qquad c_0\ne0 .
$$
具体先写 $y=u^{R+a}b(u,v_0)$，$dx\wedge dy$ 的阶要求 $\partial_{v_0} b$ 恰有一阶零，所以 $b(0,v_0)$ 为常数并可改取 $v$。在一般 $U$ 上，G552b 的 $R$ 个根选择现在只给 $R/a$ 个不同首系数，每个重复 $a$ 次，因为 $\gcd(R,R+a)=a$。不同轴点也给同一套首系数，比较 $x^{(R+a)/a}y^{R/a}$ 在 $D$ 上的常数即可。在 $U$ 的 $qB$ 个一次因子中，与当前首系数相同的恰有 $a qK$ 个。计阶得到
$$
                 RA=(R+a)B+aK,\qquad
                 A=(R+a+a/R)K .                              \tag{564a}
$$
若将每组只加一次，第二项会误作 $K$，这在 $a>1$ 时不正确。
