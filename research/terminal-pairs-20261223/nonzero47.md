# 在第二个频率处得到非零

## G1853a　把非零剩余类整体保留

取 $1\le n\le R$ 使 $n\equiv g\pmod R$，此时 $n\le s$。如 G1851b，(1850) 中只剩 $u\equiv1\pmod H$。因 $H>1$，恰为 $u=1+Hj,\ 0\le j<w$。由 $X=Y$，除去非零常数
$$
                   Rz^n\{(a/z)^g-(b/z)^g\}/(gH)
$$
后得到
$$
     \sum_{j=0}^{w-1}X^j
       \left(\frac1{j+\beta}+\frac1{w-j-\beta+y}\right)=0,
       \qquad \beta=1/H\in(0,1),\quad y=n/(gH)>0 .            \tag{1853}
$$

## G1853b　转过同一个角度后实部为正

第二项把 $j$ 换成 $w-1-j$。由等比求和，左端为
$$
 \int_0^1(1-t^w)
       \left(\frac{t^{\beta-1}}{1-tX}
            +\frac{t^{y-\beta}\overline X}{1-t\overline X}\right)\,dt .
$$
两个指数都大于负一。因为 $w$ 奇，$X\ne-1$，取模长一的 $\lambda$ 使 $\lambda^2=X,\ \operatorname{Re}\lambda>0$。将括号内两项同乘 $\lambda$，除各自的实幂外，所得复数互为共轭，实部都是
$$
               (1-t)\operatorname{Re}\lambda/|1-tX|^2>0
                                      \qquad (0<t<1).
$$
所以积分非零，违反 (1853)。这就排除了 $C_0=z\mu_R$。
