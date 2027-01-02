# 低重根给幂和留下多少极阶

## G7311a　用实际首幂量化

对 $a\in J$ 记 $d_a$ 为全部非原线纵根的最高极指数。由 [G248](../rulings-20261219/orders18.md)，$0<d_a<1$。定义
$$
        P_a=\max\{3\lfloor2d_a\rfloor,\ 2\lfloor3d_a\rfloor\}
                 \in\{0,2,3,4\}.
$$
因均值在 $a$ 正则，$h(a)\ne0$，有 $C_j$ 的极阶至多 $\lfloor j d_a\rfloor$。故 $C_2^3-C_3^2$ 在 $a$ 的极阶至多 $P_a$。若 $j_a=1$，G7305 的论证只需此处的 $A_a=3$ 和 $B/h_{\rm prefix}=3$，得 $d_a=1/r,\ r\ge2$。于是 $r=2,3$ 时分别给三、二，$r\ge4$ 时给零。

## G7311b　把剩余极点全部清除

令
$$
         \Psi(x)=\left(\prod_{a\in J}(x-a)^{P_a}\right)
                              \big(C_2^3-C_3^2\big) .
$$
它是多项式，次数至多 $6D+\sum P_a$。G7310 给 $h\mid\Psi$。于是
$$
            R>6D+\sum_{a\in J}P_a
                 \quad\Longrightarrow\quad C_2^3=C_3^2 .
$$
这里即使 $D$ 为负，仍应先将无穷处的消失阶计入总次数，再与高重根个数比较。只知次数相等时 $\Psi$ 可以是 $h$ 的非零常数倍，不能直接用此论证推出恒等式。
