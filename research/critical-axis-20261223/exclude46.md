# 两端的第一次下降互相矛盾

## G1792a　两个二次式的常数项也相同

在 G1788 中若 $c$ 偶，则 $4\mid 2c-4=S-1$。在两端分别用 G1791b，因 $\phi$ 的偶性，(1791) 可写成
$$
 B_\varepsilon=P_\varepsilon'(\alpha x^2+\xi_\varepsilon)
             -\frac{8\alpha x}{S-1}P_\varepsilon,\qquad
          \alpha=\frac1{k-2/(S-1)} .
$$
偶性也可直接从 G1791a 的矩阵逆读出，减去的核元是偶式。$\alpha$ 由 $\operatorname{lc} B_\varepsilon=4$ 确定。因 $a\ge2B>2$，(1789a) 说明 $\Delta B$ 在 $x^{4k-1}$ 的系数为零，且所有含 $\Delta P$ 的项次数至多 $4k+1-a<4k-1$。唯一可能的贡献是 $4k(\xi_+-\xi_-)$，故 $\xi_+=\xi_-$。

## G1792b　比较第二个系数

在 $x^{4k+1-a}$ 处相减，(1789a) 给出
$$
    2\gamma
       =\alpha\left(4k-a-\frac8{S-1}\right)\gamma
       =(4-\alpha a)\gamma .
$$
由于 $\gamma\ne0$，只能有
$$
                a=2/\alpha=2k-\frac4{S-1}<2B ,
$$
违反 G1789a。由此得到
$$
 \boxed{\qquad \eta=1,\quad r_0=0,\quad C=2
                        \quad\Longrightarrow\quad c\text{ 为奇数}.\qquad} \tag{1792}
$$
该矛盾没有从有限取值中推测非零性，也没有要求对两端的第二目标作同一个非平凡变换。
