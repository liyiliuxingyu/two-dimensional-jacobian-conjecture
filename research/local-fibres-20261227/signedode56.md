# 混合正负方向时首面方程的完整判据

## G3035a　只固定这一层的整数

取正整数 $M,J,j,f$，$\gcd(j,f)=1,\ W=jM-fJ>0$。给定 $M=L+f\sum_i\mu_i$，$L\ge0$，$v\ge1,\ \mu_i>0$，$f=1$ 时 $L>0$。要求 $s=J/W$ 为正整数，$s\ge v$，$J_0=J-j\sum_i\mu_i,\ J_i=j\mu_i-W$ 全非零。令
$$
     \nu=j/W,\quad \lambda=\gcd(M,J,\mu_1,\ldots,\mu_v),
      \quad e=\operatorname{den}(\lambda\nu)>1,\qquad T_0=W/e .
$$
这里 $T_0=\gcd(W,j\lambda)$。设 $P_*=\sum_{i=0}^v[J_i]_+$。问题是能否选互异非零复数 $\alpha_i$ 使
$$
   H=Z^L\prod_i(Z^f-\alpha_i)^{\mu_i},\qquad
             F'-\nu\frac{H'}H F=1                              \tag{3035}
$$
有多项式解 $F$。这是 [G1020](../germs-20261221/node37.md) 的同类方程。这里各根的 $\nu$ 倍重数可以分居一的两侧，允许 $M\nu\le M$，故需重新排列零点和极点。

## G3035b　两列正整数

对有序下标 $0,\ldots,v$，$T_0$ 整除所有 $J_i$。取两列
$$
     \mathcal P=\{J_i/T_0:J_i>0\},\qquad
     \mathcal Z=\{-J_i/T_0:J_i<0\}\ \sqcup\ \{e\}^{s-v}.
$$
按重数列项。$L=0$ 时仍给 $i=0$ 一项 $e/f$，这一次数计入普通零点。两列之和各为 $D=P_*/T_0$，总项数 $s+1$。令 $g$ 是两列所有项的最大公因数。以下证明
$$
  \boxed{\quad (3035)\text{ 有所要求的解}
             \quad\Longleftrightarrow\quad D/g\ge s .\quad}     \tag{3035a}
$$
