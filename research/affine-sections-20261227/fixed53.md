# 非零平移在不动点上的一阶限制

## G2484a　不动点必为非零的对角根

设 $w=ct+b_0$ 给普通分量。由 G2471、G2478，$b_0\ne0,\ c\ne1$，故有唯一不动点 $\omega=b_0/(1-c)\ne0$，且 $h(\omega)=0$。在该处取 $L_*=-E(\omega)/\omega$，写
$$
       A_*=\frac{E(\omega)^2}{\omega}Q'(\omega)-\alpha,
            \qquad H_*=H(L_*,\omega).
$$
沿分量对 $t$ 求导，并以 $F_L$ 作第一列取行列式，得
$$
        cH_*=X_L Q'(\omega)-Y_L P'(\omega)=A_* .
$$
最后一步用 $Y_L=-E,\ X_L=(2E^2-CE)/w$ 及 $BQ'-EP'=\alpha$。

## G2484b　对角根重数与临界性

在整条 $L=-E(w)/w$ 上有 $F=(P-Eh/w,Q)$。沿它取导数并作同一行列式，得到
$$
          H_*=A_*-\frac{E(\omega)^2}{\omega}h'(\omega),
          \qquad
          (c-1)H_*=\frac{E(\omega)^2}{\omega}h'(\omega).      \tag{2484}
$$
因 $E(\omega)\ne0$，不动点恰在 $h$ 的重根上当且仅当该图点临界。在单根上斜率确定为 $A_*/H_*$，平移也随之确定。重根时两者同时为零，不能除以 $H_*$ 来排除。普通分量在这里仍只用掉一个零阶，因为 $w-t$ 是斜率非零的一次式，其余阶数须由别的普通分量承担。
