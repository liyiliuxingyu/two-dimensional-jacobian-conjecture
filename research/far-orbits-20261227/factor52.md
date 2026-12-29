# 两张图中同时取最大公因式

## G2318a　因式和次数

记 $v$ 为 $C$ 的远支数，$V,A,D$ 为它与 $\mathcal V,\mathcal A,\mathcal D$ 的有限交数。由 [G326](../contact-20261220/balance20.md)，
$$
      \deg(t|_C)=\deg(w|_C)=v,\qquad
      A=rv+V,\qquad D=(Nr+1)v+dV .
$$
在第一图取
$$
         G=\gcd\big(X-P(s(w)),Y-Q(s(w))\big).
$$
这正是 $C$ 的约化方程。事实上公因式给出图上的曲线，而 $F$ 有限，故曲线不可能落在固定 $t$ 上。每条曲线一般点处 $dF$ 可逆，因为 $\mathcal B\ne\mathcal E$。矩阵 $dF-d(\Gamma\circ s\circ w)$ 的秩至少一，故最大公因式无重因子。同样的证明在第二图成立。由 [G2065](../axis-defect-20261226/polygon49.md) 逐项相乘，适当定常数后
$$
 \begin{gathered}
  {}[L^v]G=w^V,\quad \deg_LG=v,\quad \deg_wG=A,\quad
  [w^A]G\in\mathbb C^*,\\
  G_2=T^{v-mV}G(T^{-1},T^m Z-\Phi(T))
 \end{gathered}
$$
给出第二图方程。再按 $L,w$ 的权 $r,1$ 计，$G$ 的权为 $A$。确实在 $w=\infty$，其 $v$ 根分别以互异的 $\kappa w^r$ 开头，见 [G325](../contact-20261220/ends20.md)。

## G2318b　沿第二条纤维

令 $k=\operatorname{ord}_0\Phi$，由 [G2067](../axis-defect-20261226/onlynear49.md) 有 $1\le k<m$。在 $\mathcal V$ 上 $w$ 恰有 $k$ 阶零。因此
$$
           k V\le v,\qquad V\le i .
$$
后一式可直接用 $G_2(0,Z)\mid X(0,Z)-P(s(0))$，这里的 $X(0,Z)$ 按第二图取，次数为 $i$，且 $G_2(0,Z)$ 的次数恰为 $V$。
