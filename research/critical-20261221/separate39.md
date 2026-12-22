# 分开计算每组根的贡献

## G1163a　允许两种幂次符号不同

固定 $b$，暂略下标。按 (1161) 的两组中心分解两个多项式，分别取幂。把每一组的两种幂相乘，得到
$$
 R=\left(\sum_{i\ge0} a_i(z-\alpha)^{m-i}\right)
   \left(\sum_{j\ge0} b_j(z-\beta)^{km-j}\right),\qquad
              a_0=b_0=1 .                                   \tag{1163}
$$
两组根的常数项不同，所以各组的根集合在开根旋转下不变。以中心为原点的首一因子系数都在 $\mathbb C[[f]]$ 内。降次 $i$ 的初等对称式的阶至少是根差下界的 $i$ 倍。逐项二项展开、再相乘，仍有
$$
     a_i,b_j\in\mathbb C[[f]],\qquad
          \operatorname{ord}_f a_i\ge ci,\qquad
          \operatorname{ord}_f b_j\ge\delta j .
$$
这里特意在每组内先合并 $\Phi$ 与 $\Psi$，两组的总幂都是整数。若分别在分数幂上判定何时出现负幂，会失去这一点。

## G1163b　取系数所需的有限截断

把 (1163) 展为 $z$ 的降幂。只有 $i+j\le mB+1$ 的项可贡献 $I$。其中 $i\le m$ 且 $j\le km$ 时乘积是多项式。其他项或者 $i\ge m+1$，或者 $j\ge km+1$，中心的平移不降低 $f$ 阶。因此
$$
  \operatorname{ord}_b I\ \ge\
       \min\{c(m+1),\lceil(km+1)\delta\rceil\}
       =cm+\lceil\delta-m\mu\rceil .                         \tag{1163a}
$$
末式因 $\delta<1$。这个下界允许 $I=0$，按惯例此时阶为无穷大。
