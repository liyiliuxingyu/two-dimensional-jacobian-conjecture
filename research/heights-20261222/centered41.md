# 直接解二次坐标的雅可比方程

## G1421a　配方

继续 G1420。比较最高系数，由 $2l+1$ 为奇数，$Q$ 的首系数必为一个多项式的平方。于是
$$
           z=A(x)y+b(x),\qquad Q=z^2+u(x),
        \quad A\in\mathbb C[x]\setminus\{0\},\quad
                        b,u\in\mathbb C(x).
$$
把 $P$ 写成 $x,z$ 的函数，雅可比条件化为
$$
                      2zP_x-u'P_z=K/A .                      \tag{1421}
$$
偶于 $z$ 的部分写成 $R(x,Q)$，对左端的贡献为 $2zR_x$，下标指固定 $Q$。因这是奇部，必为零，故 $R\in\mathbb C[Q]$。从 $P$ 减去它，仍在原多项式环中。

## G1421b　剩余的奇部

写 $P=\sum_{i=0}^l C_i z^{2i+1}$。由 (1421) 有
$$
  C_l'=0,\qquad 2C_{i-1}'=(2i+1)u'C_i\quad(1\le i\le l),
            \qquad -u'C_0=K/A .
$$
故 $u$ 非常数，$C_l=c\in\mathbb C^*$。从高到低积分，$C_i$ 是 $u$ 的次数 $l-i$ 的多项式，首项为
$$
                        c\binom{l+1/2}{l-i}u^{l-i}.
$$
积分常数只影响更低项。若 $A$ 为常数，则 $b,u$ 是多项式，$u'C_0$ 的次数至少 $l$，矛盾。
