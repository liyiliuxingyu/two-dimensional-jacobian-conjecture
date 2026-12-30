# 任意奇数时仍然只取相邻两项

## G4268a　次数和归一化

将 $U$ 分成 $\sum_iY^{p-i}P_i(t)$。令 $D_l=[z^l]D$。行列式的第 $i$ 层是
$$
  \sum_{l=0}^i \big((q-l)D_lP_{i-l}'-(p-i+l)D_l' P_{i-l}\big).
$$
$i=0$ 由 $q(n-1)-2p=h>0$ 得 $\deg P_0=n-1$。对 $1\le i\le q$，其余各项次数不增，若 $P_i$ 次数至少 $n-1$，最高乘子除以 $b$ 后至少为 $h+2i>0$，无法匹配右端。故 $\deg P_i\le n-2$。

置 $\alpha=p/q$，有 $[t^n]F^\alpha=0$，见 [G3843](../double-model-20261230/contactode65.md)。记 $L_j=[t^j]F^{\alpha-1}$，同一系数及求导给
$$
             L_{n-1}=-2bL_{n-2},\qquad L_n=bL_{n-2}.
$$
$L_{n-2}\ne0$，否则两个相邻系数为零，由二次式递推向下违反常数项为一。所除非整数乘子由 $q$ 奇、$\gcd(p,q)=1$ 保证。

## G4268b　形式比较

将高次坐标缩放，使 $P_0$ 与 $F^\alpha/(\alpha L_{n-2})$ 的常数项相同。于是 $[t^{n-1}]P_0=-qH/h$，由最高项得 $\Lambda=-qbH$。前一式可由 $F(F^\alpha)'=\alpha F'F^\alpha$ 的相邻项递推得到。写
$$
 J_i=[z^i]\sum_{j=0}^q c_j z^j D(t,z)^{(p-j)/q},\qquad
                         E_i=P_i-J_i ,
$$
按 $E_i(0)=0$ 顺次选择 $c_i$。
