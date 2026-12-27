# 两条分量的所有极阶

## G565a　交数不一定是整数

在 (564) 下，$w$ 的矩形仍为 $(A,B)$，同 G553a。$y$ 在整张 $\mathcal Z$ 正则，故 $y$ 无穷各组仍全为极组。G553b 的比较保留 $b=mr$ 后得到
$$
          2\delta'=qm'-\epsilon',\qquad
           b\delta'=pm'-(1-\epsilon'),\qquad qb-2p=r .
$$
所以每组 $m'=m,\delta'=\delta,\epsilon'=1$。首式相除的次数为 $m(q+1)/2-\delta-1=a$，每组有 $a$ 个 $T$ 根，故有一个 $P_0$ 根。得 $\deg_x T=Aa/m$。

在特殊线 $E$ 上，$x$ 在 $M=\infty$ 仍不能有极点。由 (550)
$$
             a\sum_{P\in E\cap D}\operatorname{ord}_{D,P}w
                          =\nu a r .
$$
各点只有 $E$ 一条特殊线经过，且 $w$ 沿它的阶为 $\nu a$。故总局部交数为 $r/a$，可以不是整数。无需使用奇异面交理论也能直接核对。取图上 $E,D$ 两条约化原像曲线的通常交数除以群阶。$w$ 限制到 $D$ 的阶就是这个商乘 $\nu a$，因为图上到 $D$ 的参数次数为群阶。交换两条曲线，以 $1/x$ 替代 $w$，限制到 $E$ 得同一个商乘 $R$。所以
$$
             \deg_y P_0=Rr/a,\qquad
             \deg_y T=Rr,\qquad
             \deg_x P_0=A/m .                                \tag{565}
$$
这次 $\deg_y P_0$ 与 $Rr$ 要区分。由 $P_0$ 是 $w$ 的因子仍知这些次数给出矩形顶点。

## G565b　首步必须在有限次后失效

用 G554a 对 $y$ 及 $T^{-1}\{w,-\}$ 作同一测试。结合 (564a) 得
$$
      0<L_*
          =A(Rr+1)-RK(Aa/m+1)
          =A(1-R/m)-RK .
$$
若 $R\ge3a$，则 $R\ge m$。若 $R=2a$，则
$$
                 L_*/K=(3a+1/2)/(2a+1)-2a<0 .
$$
两者都矛盾，故 $R=a$。于是
$$
      \boxed{\qquad A=mK,\quad B=aK,\quad
             \operatorname{ord}_D y=2a,\quad L_*=K .\qquad}    \tag{565a}
$$
因此 $z=x(x^2 y-c_0)^a$ 是 $\mathcal Z$ 上正则函数。在 $D$ 一般点有 $x=\xi^{-a}$，$x^2 y-c_0=\xi\eta$，故 $z=\eta^a$。当 $a=1$ 时恰好回到 G556。
