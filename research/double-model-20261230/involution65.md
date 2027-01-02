# 次数一时交换串的化简

## G3829a　用交换表示固定 S 的操作

设 $a=1,\ D(T)=T-\alpha$。除 $C_R$ 外使用交换 $E$，
$$
      W_1=WQ^3-\beta Q^2-\alpha Q=S,\quad Q_1=1/Q,\quad
      \beta_1=-\alpha,\quad\alpha_1=-\beta,\quad J_1=-J/Q .
$$
$E^2$ 是恒等。按从左到右的操作顺序，$A_P=E C_{-P(W)/W} E$。确实第一次交换后 $Q_1=(f-\alpha)/S$，平移恰使 $f$ 增加 $P(S)$，末次交换恢复 $S$ 和 $\alpha$，把 $\beta$ 改成 $\beta+\alpha P'(0)$。

## G3829b　消去中间的常数

允许临时用常数缩放 $T_{\mu,\lambda}$，
$$
          (W,Q,\beta,\alpha)\longmapsto
           (\mu W,\lambda Q,\mu\lambda\beta,\mu\lambda^2\alpha),
                         \qquad \mu\lambda\ne0 .
$$
直接代入，有
$$
   E C_c E=C_{1/c}\,E\,T_{-c^3,-1/c^2}\,C_{1/c}
                               \qquad (c\ne0).                \tag{3829}
$$
例如右端的最终 $Q$ 为 $Q/(1-cQ)$，最终 $W$ 为
$$
        W(1-cQ)^3+\beta c(1-cQ)(2-cQ)-\alpha c^2(1-cQ).
$$
两边参数都为 $\beta-c\alpha,\alpha$，体积系数由坐标决定。该式少用一次交换。$c=0$ 直接消去两次。
