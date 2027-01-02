# 临界有理函数恰好生成剩余域

## G6300a　单项式赋值的识别

在 G6299，有
$$
       \overline{\Theta^e/t}=(-1/N)^e\,\frac{R(x)^e}{P_0(x)^{1/(pb)}} .
$$
分母属于 $\mathbb C[x]$，见 [G2905](../local-fibres-20261227/finevalues56.md)。略去非零常数，记右端为 $Z_0(x)$。由 [G245](../rulings-20261219/moving18.md)，
$$
       Z_0'/Z_0=e/R,\qquad
       C_0:=\deg Z_0=\sum_{A_c>B}(A_c-B)/b>0 .
$$
因此 $\Theta^e/t$ 的剩余超越 $\mathbb C$。若 $\deg R>1$，以后将 $Z_0$ 再乘常数使 $Z_0(\infty)=1$。若 $R$ 一次，则归一成 $(x-c)^{-(A-B)/b}$。

## G6300b　双向包含

$\mathbb C(t,\Theta)=\mathbb C(\Theta^e/t,\Theta)$。先在第一生成元上取有理函数域，其每个非零元素赋值为零，剩余映射单射。再对第二生成元取多项式，不同幂的值不同，故任意值为零的商的剩余属于 $\mathbb C(Z_0)$。反向包含显然，由 G6299 得
$$
                  \kappa(v|_K)=\mathbb C(Z_0(x)).
$$
特别 $v$ 在 $L/K$ 的分歧指数为一，剩余次数恰为 $C_0$。这给 [G245](../rulings-20261219/moving18.md) 的次数下界另一种证明，并区分一般竖直无穷除子与其他可能在同一目标赋值上方的除子。
