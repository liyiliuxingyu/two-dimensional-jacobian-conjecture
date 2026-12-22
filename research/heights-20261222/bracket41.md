# 用目标偏导限制任意拉回多项式

## G1416a　最高权关系

令 $H\in\mathbb C[u,v]$ 非常数，以 $p,q$ 为权，最高权为 $D$，最高权部分为 $H_D$。令 $j$ 为 $v^p-u^q$ 在 $H_D$ 中的重数，允许为零。给出一个适于此处偏次数的估计。方法可与 [Makar-Limanov 与 Yu 论述的次数估计](https://ems.press/content/serial-article-files/31634#page=2) 对照，下面直接证明所用版本。

由 G1415，代入关于 $y$ 的首项时，核恰是 $(v^p-u^q)$。事实上除以这个首一式，余式的 $v$ 次数小于 $p$，其中不同单项式的权因 $(p,q)=1$ 而不同，不能抵消。$j$ 次求 $v$ 偏导后，最高部分不再被该因子整除，因为模该因子只剩
$$
             j!(p v^{p-1})^j H_D/(v^p-u^q)^j ,
$$
其中除法先在多项式环内做。故
$$
             \deg_y (\partial_v^j H)(P,Q)=(D-jq)C .
$$

## G1416b　逐次回推

在 $(x,y)$ 上 $K=J(P,Q)$ 仍为非零常数。对任何目标多项式 $R$，
$$
              K R_v(P,Q)=J(P,R(P,Q)).
$$
右边的 $y$ 次数至多为 $pC-1+\deg_y R(P,Q)$。反向使用 $j$ 次，得
$$
 \boxed{\quad
 \deg_y H(P,Q)\ge (D-jpq)C+j\big((pq-p-q)C+1\big) .
 \quad}                                                        \tag{1416}
$$
$D-jpq\ge0$。这一结论不要求 $H$ 是坐标，也不要求它的任意一般纤维有理。
