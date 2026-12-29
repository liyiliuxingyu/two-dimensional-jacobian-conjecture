# 间隙至少与第一次破坏旋转的次数相等

## G2252a　解出两个投影

用 (2250) 写 $V,W$，置 $u=p+q-l$。由 G2251，
$$
       V'+uW=\epsilon n\phi_k z^{K-1-k},\qquad
            \deg V\le K-k,\quad\deg W\le K-1-k .
$$
$V$ 无常数项。若它有低于 $K-k$ 的首项，则 G2250a 的最低次矛盾不变，因为给定项还未出现。若 $V=0$，$W$ 的给定首项也导致同一矛盾。故 $V=c z^{K-k}$。若 $W\ne0$，它只能有一个比 $V$ 低一次的项，仍违反 (2250) 中第一坐标的正则性。因此
$$
  V=\frac{\epsilon n\phi_k}{K-k}z^{K-k},\quad W=0,\qquad
       (C,D_*)=\frac{n\phi_k}{K-k}\,z^{1-k}(A',B') .
                                                               \tag{2252}
$$
因二者为多项式，必须 $\lambda\ge k$。

## G2252b　换图约束另给下界

若 $k<m$，G2251b 的第一项取整量严格大于 $k$，故 $C$ 的 $z^{a-k}$ 项只能来自首层 $U_m^i$，即 $i\phi_k$。这里 $a=mi$，没有其他同样高的 $L$ 次数项。与 (2252) 比较得
$$
               i=\frac{n a}{K-k},\qquad k=K-mn=m-1 .
$$
若 $k\ge m$ 则已有所需下界。故对任意公共旋转阶 $s>1$，
$$
              \boxed{\qquad m-1\le k\le\lambda .\qquad}      \tag{2252a}
$$
例如当 $\lambda<m-1$ 时，G2247 的权上界一定取等。对 $n=1$ 也直接没有非平凡公共旋转，因为 $i=j=1$。本节未排除 $k=m-1$。
