# 将全部高次投影降到平方

## G4397a　可在 Laurent 环中平移

设 $d\ge2$。用 $W=w+p(a)$ 消去次高项，$p=A_{d-1}/(dA_d)$ 为 Laurent 多项式。记 $F(a,W)=f(a,W-p)$。按 G4396，若 $\xi$ 为 $F_W$ 的 $b$ 重根，则
$$
                     F=c_\xi+(W-\xi)^{b+1} H
$$
且 $c_\xi$ 为常数。在分裂域中延拓 $a$ 导数，固定 $W$ 求导得 $F_W\mid F_a$，因为每个重根在 $F_a$ 上至少保留 $b$ 重。二者次数相差至多一，按 $W^d,W^{d-1}$ 比较商得
$$
                        F_a=\frac{jW}{da} F_W .
$$
故非零的 $W^i$ 系数是常数乘 $a^{ji/d}$，且 $d\mid ji$。若 $s=\gcd(j,d)>1$，则 $F$ 为 $a^{j/s}W^{d/s}$ 的常系数 $s$ 次多项式，在复数上分解，违反既约性。

## G4397b　只有一个临界值

因此 $F=c_0+c_d a^j W^d$，$c_0\ne0$。唯一临界水平 $f=c_0$ 在公共开集中非空，且由 G4395 的偏导公式得保持，故 $\nu=1$。于是
$$
       (W^\iota/W)^d=(a/a')^j=\lambda^{-j}a^{2j}f^{Lj}.
$$
在 $a=0,\ f=0$ 分别取阶，得 $d\mid 2j,\ d\mid Lj$。由互素性且 $d\ge2$，得到 $d=2,\ L=2l$，其中 $l\ge1$，且 $j$ 奇。这复查了 [G4324](../quartic-support-20261230/constantvalues71.md) 和 [G4325](../quartic-support-20261230/squarepencil71.md) 的平方归约。
