# 从最低权取出的多项式保留乘法

## G4464a　不另添赋值域

对有理数 $a\ne0$ 记 $\operatorname{ac}(a)=a\pi^{-\nu(a)}\bmod\pi$。固定 $\sigma\in\mathbb Q$，对非零 $F=\sum a_j Z^j\in\mathbb Q[Z]$ 定义
$$
  w(F)=\min_j(\nu(a_j)+j\sigma),\qquad
  I(F)=\sum_{\nu(a_j)+j\sigma=w(F)}\operatorname{ac}(a_j)T^j
                            \in\mathbb F_\pi[T].
$$
另记 $w(0)=+\infty$。有 $w(FG)=w(F)+w(G)$ 且 $I(FG)=I(F)I(G)$。因为在乘积某一固定次数上，达到候选最低权的各乘积项的系数阶完全相同。提出相同的素数幂后，所有较高权的项都被消去。又因多项式环无零因子，至少一处最低权能保留。

## G4464b　先剥去共同的幂

若 $\sigma$ 的最简分母为 $e$，则 $I(F)$ 的非零项次数同余模 $e$。唯一写为
$$
                       I(F)=T^{b_F}\widehat F(T^e),\qquad
                           \widehat F(0)\ne0 .
$$
于是 $b_{FG}=b_F+b_G,\ \widehat{FG}=\widehat F\widehat G$。非零标量和 $Z$ 的幂不改变 $\widehat F$ 的次数，其次数乘 $e$ 就是该斜率对应的边长，没有边时取零。对 $F(0)\ne0$，全部边长之和等于 $\deg F$，因为当 $\sigma$ 从负无穷增到正无穷，最低次数从最高次单调移到零。

这里保留 $\widehat F$，不能把 $I(F)$ 自身当作无重根的多项式。若 $\pi\mid e$，代入 $T^e$ 会带来重数。
