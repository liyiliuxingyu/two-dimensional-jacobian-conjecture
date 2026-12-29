# 任意多个不同根的通用方程

## G2807a　保留根的分拆类型

固定 $q,p,a$，$R$ 的一个根平移到零，重数 $l$，另有 $v\ge1$ 个不同的非零根 $\beta_j$，重数 $k_j$。置
$$
      \begin{gathered}
      m=pl,\quad h_j=pk_j,\quad h=\sum h_j,\quad
      M=m+h,\quad D=qM-m-1,\\
       Q(w)=\prod_{j=1}^v(1-w/\beta_j)^{h_j}
                                  =\sum_{i=0}^h c_i w^i .
      \end{gathered}
$$
$R$ 的首系数可吸收到常数中。在 G2781 取 $S=\lambda=s^q,\ t=sx$，用 G2793 的 $P_j$ 得到
$$
            J_Q(x,\lambda)=\sum_{i=0}^h
                           c_i\lambda^i(x-1)^i P_{m+i}(x).
                                                               \tag{2807}
$$
$q,p$ 的互素条件仍保留。该式的双次数恰为 $(D,h)$。对固定 $x$ 是否整条消失还需检查，常数项 $P_m$ 与最高项 $(x-1)^h P_M$ 的互素性不能直接引用相邻两项的结论。

## G2807b　不要预设余因子互素

若 $c_1\ne0$，由 $P_m,P_{m+1}$ 互素，可直接排除 $x$ 常值分量。若 $c_1=0$，则可能要查更多 $P_j$ 的最大公因式。本章以后的开集论证允许 $c_1=0$ 的情形被排除。在 $\lambda$ 为常数的方向，$x$ 的最高次系数仍为非零常数乘 $\lambda^h$，并且两端均非零多项式，所以不会有 $\lambda$ 纤维分量。
