# 等权将全部低位强制为偶数

## G4617a　对最简分母取余

写 $\lambda=b+\kappa\sigma$，其中若 $l\le t$，则 $b=l,\ \kappa=1$，否则 $b=t,\ \kappa=2$。由 $a+S\sigma$ 为整数与 G4616，得
$$
                   P\mid 2S+\kappa .
$$
令 $\Delta=\sum_{j<i}\delta_jP_j$，则 $2S=P-1+2\Delta$。又
$$
         0\le 2\Delta+\kappa-1
            \le 2(P-1)/(\pi-1)+1<P .
$$
因此 $\kappa=1$，每个 $\delta_j=0$。特别 $n_0=g$ 偶，得 $\pi\equiv1\bmod4$。所有模四为三的素数在同时例外中也没有第一族共同边。

## G4617b　深度也完全确定

由 [G4595](../punctured-graphs-20261230/bound74.md) 中 $2a$ 的精确和式，$\sigma_i=0$，此时
$$
           i+\sigma=2a=l+\sigma,\qquad i=l\le t .
$$
所以前 $i$ 位均为 $g$，且 $J=n_l\ne g$。第一族如仍存在，只需检查一个位置。其下一步限制来自 G4616 中没有消去的相对系数，不能仅看四次与三次的大小。
