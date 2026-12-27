# 近支首多项式的高阶矩

## G2222a　消去全部常数项的影响

仍假定 $N\nmid H_0,\ D(1)\ne0$。令 $A$ 如 (2221)。对每个 $1\le k\le B$，
$$
   \sum_{\rho\in I}(V_\rho-1)^k-A(V_1-1)^k
             \in \mathbb C[[x]]+u^\beta\mathbb C[[u]] .       \tag{2222}
$$
由 G2221 代入 G2219b 后，$A_{j0}y^j$ 是整幂，故直接用二项式公式。零次时两边的常数允许不同。这里所有差分系数都是常数，避免用 $V_1$ 去乘含未知整幂的式子。

当且仅当下述取系数条件均满足时，以下给出的直接取首项论证适用，
$$
              1\le k\le B,\qquad kH_0<\beta,\qquad N\nmid kH_0 .
$$
此时
$$
           \boxed{\qquad
          \sum_{\rho\in I}\left(\frac{D(\rho)}{D(1)}\right)^k=A .
                        \qquad}                               \tag{2222a}
$$
只取 $u^{kH_0}$ 项即可。即使中间某个正整数 $i<k$ 有 $N\mid iH_0$，也不会影响本次取系数。

## G2222b　同一斜率的整列

置 $l=N/\gcd(N,H_0)>1$，$b=\min\{B,\lfloor(\beta-1)/H_0\rfloor\}$。对 $1\le j<l$，记 $z_\rho=D(\rho)/D(1)$。则
$$
             \sum_{\rho\in I}z_\rho^j(z_\rho^l)^i=A
                      \qquad(i\ge0,\ j+li\le b).
$$
当 $D$ 是一个单项式时，$z_\rho=\rho^h$，这里 $h$ 是该项的正次数。由 [G2191](../boundary-orders-20261226/separate50.md)，对任意正整数 $a$，所有 $\rho^a$ 两两不同，且都不为一。因为每个 $\rho$ 在某个素位为非单位，其余根在同一处都是单位。
