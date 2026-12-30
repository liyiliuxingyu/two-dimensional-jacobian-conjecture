# 选长边后对合的另一端

## G3959a　先判定底值

现在选 G3895 中满足长边条件的 $t$。原始目标记作 $V_{\rm old}$，$n_0=\deg_y V_{\rm old}>0$，首系数次数至少 $n_0$。记
$$
     s=\deg_y H>0,\quad H_0(t)=[y^s]H,\quad
                T_1=t^\iota,\quad Y_1=y^\iota .
$$
这里 $T_1$ 与商面的 $T$ 无关。$\nu^\iota$ 正是固定 $T_1$ 取 $Y_1=\infty$ 的赋值。因为
$$
        \omega=H(T_1,Y_1)\,dT_1\wedge dY_1 ,
$$
它在该处的极阶是 $s+2$。原始 $V_{\rm old}$ 不变，在这里仍有 $n_0$ 阶极。

若 $t$ 有极或剩余非常数，[G243](../rulings-20261219/hamilton18.md) 的极阶不等式给 $n_0\ge n_0(s+1)$，矛盾。因此有唯一常数 $\beta$ 使
$$
      t-\beta=C(T_1)Y_1^{-r}+\cdots,\qquad r>0,\quad
                          C\in\mathbb C(T_1)^\times .
$$

## G3959b　体积比的首系数有高重零点

令 $D_\beta=\operatorname{ord}_\beta H_0$。在此赋值 $H=1/H(T_1,Y_1)$ 的带符号极阶为 $-s$。对 $H$ 用同一极阶估计，得
$$
            -s\ge s(s+1)+(s-D_\beta)r,\qquad
                   (D_\beta-s)r\ge s(s+2).                  \tag{3959}
$$
特别 $D_\beta>s$。这一项的负号源于取倒数。以下将确定 $H_0$ 的所有零点。
