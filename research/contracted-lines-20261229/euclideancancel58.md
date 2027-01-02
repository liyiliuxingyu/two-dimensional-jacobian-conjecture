# 在参数的一元多项式环做一次除法

## G3189a　两个小次数因子

由 (3188)，
$$
         P=-\frac{E(T)}{W(T)}+
                       \frac{B_0(T) C_0(T)}{W(T) H} .
$$
在 $\mathbb C[t]$ 中作欧几里得除法，写
$$
           -E=W L+R,\qquad \deg R<\deg W,\qquad
                           \deg L=n-b=i .
$$
置 $Z=P-L(T)$，则 $Z$ 非常值，由 $[P,T]\ne0$。在函数域中，
$$
            Z=\frac{R(T)}{W(T)}
                   +\frac{B_0(T) C_0(T)}{W(T) H} .
$$
第一项次数为负或恒零，第二项次数为 $d-\deg H$。所以
$$
              \deg Z+\deg H=d,\qquad
                         0<\deg H<d .                        \tag{3189}
$$

## G3189b　余项不能非零

上式等价于 $W(T) Z H=B_0(T) C_0(T)+R(T) H$。若 $R\ne0$，令 $G=\gcd(W,R)$。则 $G$ 在 $\mathbb C[t]$ 中整除 $B_0 C_0$，因为代入非常值多项式 $T$ 后有此整除，一元 Euclid 余项若非零将因次数较小不可能被除式整除。约去 $G(T)$ 后，在模 $(W/G)(T)$ 的环内，$H$ 同余于某个 $J(T)$，其中 $\deg J<\deg(W/G)$，由 Bézout 等式取得。

因为 $R$ 次数小于 $W$，$W/G$ 非常值。$H$ 次数严格小于 $d$，而余式 $J(T)$ 的次数也小于 $(W/G)(T)$ 的次数。故只能 $H=J(T)$。这迫使 $H$ 为常数，与 (3189) 矛盾。因此 $R=0$。再用同一除法余式理由，有
$$
            W\mid B_0 C_0,\quad W\mid E,\qquad
                        ZH=(B_0 C_0/W)(T) .                  \tag{3189a}
$$
这里须在 $\mathbb C[t]$ 而非在有理函数域内取余数。
