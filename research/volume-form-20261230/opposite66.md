# 另一侧的判别式也是多项式

## G3931a　逐个检验低阶系数

写
$$
            D_1(V,W)=C(V)+\sum_{i\ge1}C_i(V) W^i .
$$
在 $E_a$ 上取 $s=V-a,\ k=k_a,\ c=c_a$。函数 $W/s^k$ 的剩余非常数，由 [G3820](../double-model-20261230/factors65.md)。因此沿 $E_a$ 对各项取最小阶时，不同 $W$ 次幂不能相消。由 [G3821](../double-model-20261230/ratio65.md)–[G3822](../double-model-20261230/branchpoint65.md)，$\operatorname{ord}_{E_a}z=(k+c)/2$。所以
$$
       \operatorname{ord}_{a} C_i+i k_a\ge c_a,\qquad
        L_i(V):=\frac{P(V)^i C_i(V)}{C(V)}\in\mathbb C[V].
$$
余下的系数界来自权 $(q,1)$，即
$$
          \deg L_i\le Mi-\lceil i/q\rceil .
$$
这同时允许 $k_a<c_a$。若只按 $C\mid P$ 去约分，就会遗漏这类中心。

## G3931b　固定 T 的整式图

令 $B(V)$ 首一且 $B^2=PC$，在 $T\ne0$ 处置 $z_T=z/B(V)$。因
$$
        z_T^2=T^{-1}\left(1+\sum_{i\ge1}L_i(V)T^{-i}\right),    \tag{3931}
$$
它在那里正则。右侧在 $\mathbb C[V,T,T^{-1}]$ 平方自由。倒置 $P$ 后只是原二次式的可逆换元及平方单位。沿 $V=a$ 又因括号中常数项为一，右侧不含该因子。于是该双覆盖余维一正则，超曲面给正规性。这张图已经是 $Z$ 的整个 $T\ne0$ 开集。
