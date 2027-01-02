# 用常数扩张的迹把幂根降回去

## G3313a　保留一个非零倍数

取有限 Galois 常数扩张 $k'/k$ 使 $Z\in Lk'$。对 $\sigma\in\operatorname{Gal}(Lk'/L)$ 有 $\sigma(Z)/Z\in\mu_n\subset\mathbb C^*$，因为 $Z^n=T$。存在 $\lambda\in k'$ 使
$$
            W=\operatorname{Tr}_{Lk'/L}(\lambda Z)\ne0 .
$$
否则 $k'$ 张成 $Lk'$ 这个 $L$ 向量空间，将使非零元素 $Z$ 与整个空间的迹配对为零，违反可分性。于是
$$
   W\in L,\qquad W/Z=\sum_\sigma \sigma(\lambda)\,\sigma(Z)/Z
                       \in (k')^*,\qquad W^n/T\in k'\cap L=k .
$$
由 G3202b，$W^n\in K$ 迫使 $W\in K$。但 $T=0$ 在 $k(T)$ 上的赋值给 $n\operatorname{ord}_0 W=1$，违反 $n>1$。

## G3313b　没有项数限制的必要条件

故对任意这样的中间域和任意本原方向，均有
$$
                   \boxed{\ \sum_{D\subset B_L}h_D b_D>0\ } .
                                                               \tag{3313}
$$
特别不能让所有真实分歧分量都落在 $P^e/Q^d$ 的常值纤维里。由 G3310a，若一个分量在该方向上为常值，其值只能是 $A_0^e/B_0^d$。至少还须有一个非常值分量。

若 $a,b$ 取别的方向，本节同样适用。对单个分量而言，由次数比，$ad+be\ne0$ 时它已自动给出非常值。这里最有约束力的是 $ad+be=0$ 的方向。
