# 由三种末组给出首多项式的重数

## G3072a　对平移稳定的下界

记 $\mathcal F_j$ 为所有在有限值组有界且在每个终式自由代入上极阶至多 $j/p$ 的平面多项式。这里 $j$ 为非负整数，零多项式允许。由定义 $\mathcal F_i\mathcal F_j\subset\mathcal F_{i+j}$，$V\in\mathcal F_q,\ U\in\mathcal F_p$，并有 G3070 的 $Z_i\in\mathcal F_i$ 对 $1\le i\le r$ 成立。

固定 $F\in\mathcal F_j$ 和一处 $H=H_c>0$。以 $a$ 表示某个中心的常数项，$\mu$ 是 $A^F_c$ 在 $a$ 的重数。先将 $X^H F(c+X,T/X^3)$ 中的 $T$ 替换为该组完整中心加 $w$。平移在 $X=0$ 化为 $a$，故 $w^\mu$ 系数为单位。再以 $w=X^\sigma\xi$ 代入，极阶至少为 $H-\sigma\mu$，因为不同 $\xi$ 次数不会互相抵消。因此
$$
 D\ge \deg A^F_c\ge
 t_c\max\left(0,\left\lceil\frac{pH-j}{r}\right\rceil\right)
 +n_c\left\lceil\frac H3\right\rceil
 +z_c\left\lceil\frac H6\right\rceil.                        \tag{3072}
$$
这个估计没有要求负方向以常数为完整中心。

## G3072b　同一直线上的比较量

未分歧标记给出的实数下界为 $LH/W$。若 $z_c>0$ 则 $L=2$，故横截四次给出的实数下界为 $H/W$。终式的比较量为 $mH/W$，与取整前的数相差
$$
              \frac{pH-j}{r}-\frac{mH}{W}
                    =\frac{H-Wj}{Wr}.
$$
只要终式重数至少为 $mH/W$，就有 $D\ge BH/W$，若终式处严格大于则整体严格。此时用到了 $t_c>0$。
