# 一次顶点幂时上层至少有两张图

## G6716a　普通根给出的完整平面

令 $d=1$。对 $\varepsilon=\pm1$，$B_m(s)=\varepsilon$ 有一个恰 $m$ 重的根 $\varepsilon$，还有 $m-1$ 个普通单根。因为 $B'_m$ 只在 $\pm1$ 消失，且两点取不同值。取任一普通根 $\tau$，置
$$
                     s=\tau+T^mY,\quad z=b+cT(1-s^2).
$$
在 $T=0$ 附近 $1-s^2$ 可逆，$B_m(s)-\varepsilon$ 被 $T^m$ 整除，所以 $v_\varepsilon$ 正则。在 $T\ne0$ 而 $s=\pm1$ 的点取相应符号的下层图，重根正好消去分母。其余点直接代入。故 $U,V$ 是 $T,Y$ 的多项式。

## G6716b　区分各个开集

由 G6702，$s=c^{m-1}T^m(w-\beta)/(k_m h)$，故
$$
               dU\wedge dV=(k_m h/c^{m-1})\,dY\wedge dT .
$$
又 $J=\mathbb C(T,Y)$。如 G6710，所得为 $X_J$ 内的平面图。不同 $\tau$ 的图不能重合，因为 $s$ 在各图的 $T=0$ 上取不同常数。故至少有 $2(m-1)$ 张图。按 [G6666](../vertical-centers-20261231/pairstandard100.md)，平面不能包含不同的平面开集，故 $X_J$ 不是平面。
