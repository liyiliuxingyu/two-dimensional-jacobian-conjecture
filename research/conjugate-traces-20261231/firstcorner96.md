# 非一次辅助多项式强制全部角点标号

## G6298a　恢复纵向的记号

沿 [G245](../rulings-20261219/moving18.md) 写
$$
      R'-\frac{P_0'}{N P_0}R=1,\qquad
         P_0=[y^N]U .
$$
取 $Y_0^N=U$，$T=Y_0^B$，写 $\Omega=UV$ 的严格高于 $Y_0$ 一次的常系数部分为 $\mathcal B$。其 $T$ 指数的公分母记为 $b$，令 $e=B/b$。由 [G2905](../local-fibres-20261227/finevalues56.md)，$e$ 是保持这一部分的 $Y_0$ 相位群阶数。用 [G1369](../heights-20261222/stabilizer41.md) 的两向比较得到
$$
       \lambda=\begin{cases}
           (A-B)/b,&\deg R=1,\\
           E=A/B-1,&\deg R>1 .
       \end{cases}
$$
后一情形 $E\ge2$，且 $E$ 为唯一横极轴的横截指数，见 [G246](../rulings-20261219/norm18.md)。

## G6298b　任意中间域的局部子群

取第二种情形。由 [G6284](../omitted-exponents-20261231/uniqueaxis95.md)、[G6285](../omitted-exponents-20261231/firstpole95.md)，无论 $k$ 与 $E$ 哪个较大，$i<\min(k,E)$ 的 $a_i$ 均为常数。G6296 的 $l$ 不超过 $\min(k,E)$，而 $a_l$ 不可能是常数。因此
$$
                    \boxed{\qquad l=\min(k,E).\qquad}
$$
特别 $k\ge E$ 时，全部 $E$ 个角点变换都固定 $F$。这里包括 $F=K$ 和 $k=E$，并未使用 $F$ 非平凡或扩张本原。关于矩形上界与权次数比较的局部算术见 [Lean 源码](ConjugateBound.lean)及[检查记录](conjugateboundlean.log)。
