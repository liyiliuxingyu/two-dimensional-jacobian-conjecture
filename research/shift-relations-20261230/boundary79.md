# 平移量二的特殊列

## G4953a　三个求逆多项式

假设 $\delta_s=1,\ P_s$ 是非零常数。先把 $P$ 和 $P_s$ 分别归一化为首一。这只把每个普通列及修正列乘以一个非零常数，故下文讨论线性关系时可相应调整系数。

对 $m=2,3,4$，令 $K_m$ 是唯一多项式解
$$
                      K_m'+mK_m=mP^m.
$$
由 [G4889](../sparse-root-scales-20261230/polynomialinverse78.md) 和 [G4893](../sparse-root-scales-20261230/extracolumn78.md)，
$$
  R_0=K_4,\quad R_{e_s^{\,0}}=\tfrac{16}3 K_3,\quad
     R_{2e_s^{\,0}}=12K_2,\quad J_*=K_2 .
$$
此处只用第 $s$ 组的两次出现，与别的组有无相同总平移量无关。

## G4953b　直接相减

用平方根的二阶展开，
$$
 \begin{aligned}
       T_\diamond&=K_2/K_4,\\
       T_{2e_s^{\,0}}&=6K_2/K_4-(32/9)K_3^2/K_4^2 .
 \end{aligned}
$$
首项相消的组合必正比于
$$
        T_{2e_s^{\,0}}-\tfrac{22}9 T_\diamond
              =-\tfrac{32}9\,\frac{K_3^2-K_2K_4}{K_4^2}.
$$
只知道两边首一不足以判断右端有几次抵消。
