# 将六阶行列式写成一个加权根和

## G7625a　构造至多四次的权多项式

由 [G7612](clearcolumn112.md)、[G7616](nextrow112.md)，每个 $B_i$ 都是 $\sigma_1,\ldots,\sigma_i$ 的线性组合。把 $\sigma_j$ 全部替换成 $t^{j-1}$，记所得的 $B_i$ 为 $\mathcal B_i(t)$。于是
$$
           B_i=-\frac r\gamma
                  \sum_{\alpha\in\mathcal A}
                        \frac{D(\alpha)^4}{\alpha^3}\,\mathcal B_i(\alpha).
$$
$\mathcal B_i$ 次数至多 $i-1$。[G7618](twobytwo112.md) 的 $\mathcal C$ 对所作用的四个分量线性，故令
$$
       \Psi(t)=A_4\mathcal C(\mathcal B(t))
                         -\mathcal B_4(t)\mathcal C(A) ,
                 \qquad\deg\Psi\le4 .
$$

## G7625b　比较最高项

$\mathcal B_5$ 的四次系数为 $3+3/L$，因为只有 [G7612](clearcolumn112.md) 中 $m=0,i=5$ 的项贡献。$\mathcal B_4$ 至多三次，其他分量次数更低。因而
$$
           [t^4]\Psi=A_4 J(3+3/L).
$$
若 $w_4J\ne0$，此权多项式确为四次。即便如此，[G7618](twobytwo112.md) 的必要条件仍只是
$$
                     \sum_{\alpha\in\mathcal A}
                        \frac{D(\alpha)^4}{\alpha^3}\Psi(\alpha)=0 .
$$
权多项式本身非零不保证这个复数和非零。需要另行理解首式的根配置。
