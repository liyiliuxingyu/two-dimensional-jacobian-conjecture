# 按三次式逐层剥去最高幂

## G3429a　只在非零标记处要求有界

取 $L=F/c_U$ 或 $G/c_V$，相应置 $k=p$ 或 $q$。每项 $H^j u^i$ 满足 $ri-r\rho j\le k$。这种上界在减去同样满足该界的多项式后仍保持。依 G3428，$W_0$ 权至多一。在 $v=0$ 处的全部负标记自由代入中，$L$ 和 $W_0$ 均有界，$u$ 也有界。

若某一步余式的最高 $H$ 次为 $3k-j$，首系数为 $Q(u)$，则
$$
       N^{k-\lfloor j/3\rfloor}\mid Q,\qquad
                     \deg Q\le kn-\lceil j\rho\rceil .
$$
第一条用 G3410b 的自由参数幂次比较，无须标记有旋转。第二条是权界。写 $j=3a+s,\ 0\le s\le2$，故 $Q/N^{k-a}$ 的次数至多
$$
                  \left\lfloor (j/r-sn)/3\right\rfloor .    \tag{3429}
$$
当 $s=0$ 时，减去 $(Q/N^{k-a})W_0^{k-a}$ 即消掉首项。其系数次数至多 $\lfloor a/r\rfloor$，所以权不超过 $k$。此步允许单独出现 $u$，并未要求余式在 $g=0$ 处仍正则。

## G3429b　到第一次非三倍数为止

有限次下降后得
$$
            L=\sum_a P_a(u)W_0^{k-a}+R_L(H,u),\qquad
        P_0=1,\qquad \deg P_a\le\lfloor a/r\rfloor .
$$
若 $R_L\ne0$，其最高 $H$ 次为 $3k-j$，$s=1,2$。由 (3429) 必有 $j\ge rn$。所以在 $H$ 具有一阶极且 $u$ 有界时，$R_L=O(z^{3k-rn})$。特别，$a<r$ 的系数均为常数。这个算法没有断言余式非零时的其余各项也被 $N$ 的同一幂整除。
