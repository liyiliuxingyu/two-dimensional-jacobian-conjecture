# 首项归一化并取倒数

## G4434a　约分差异

置 $u=\pi^s A,\ u'=\pi^s A'$，则 $u$ 是单位。若 $\nu(u')>0$，按 [G4359](../quartic-support-20261230/localprime71.md)，将 $(C)_M H_M(A,C;\pi^s Z)$ 除以最高系数，得到在 $\mathbb Z_{(\pi)}$ 上首一的多项式。另一式 $H_M(A',C;\pi^s Z)$ 除常数项外都被 $\pi$ 整除，因为
$$
                 \nu((C)_j)\le \nu((2j+\epsilon)!)<j\quad(j\ge1)
$$
在 $\pi\ge5$ 时成立。模掉首一多项式，在幂基上乘第二式的矩阵约化为单位矩阵，故特征零下可逆。这里不需要第二式的最高系数为单位。

## G4434b　两个单位

下设 $u,u'$ 均为单位。因常数项为一，根非零。按 $X=\pi^s Z$ 缩放后取 $T=1/Z$，再以倒数多项式的常数项归一化。由 [G4359](../quartic-support-20261230/localprime71.md) 得
$$
 \begin{aligned}
 R_u(T)&=\sum_{k=0}^M r_k(u)T^k,\\
 r_k(u)&=\frac{n!}{(n-2k)!\,k!\,4^k}
                   \prod_{i=M-k}^{M-1}(u+\pi^s i)^{-1}.
 \end{aligned}
$$
确实 $\binom Mk(C+M-k)_k$ 正好等于阶乘分式，将 $2k$ 个连续整数分成奇偶两组即可。所有乘积中的分母均为单位。$R_{u'}$ 同式。下文各阶均以有理数的 $\pi$ 进阶计算。
