# 从头检查三项递推的虚部

## G4346a　改用对称矩阵

现在独立于前面的对合分支，回到 [G4235](../axis-contact-20261230/positive70.md)。取 $A,B$ 为实数，$C=A+B>0$，记
$$
  F_j(z)=[T^j] (1-zT)^{-A}(1-T)^{-B}
         =\frac{(C)_j}{j!}H_j(A,C;z-1).
$$
设 $F_n(z)=0,\ z\notin\mathbb R_{\ge0}$，取 $\lambda^2=z$。令 $u_j=F_j(z)/(\lambda^j\sqrt{(C)_j/j!})$，则
$$
    ((j+A)\lambda+(j+B)/\lambda)u_j
       =\sqrt{(j+1)(j+C)}\,u_{j+1}
           +\sqrt{j(j+C-1)}\,u_{j-1}.
$$
$j=0$ 时删去后一项。$u_n=0,\ u_0=1$。这是直接对生成函数求导后再归一，副对角线不依赖 $A-B$。

## G4346b　分母符号

乘 $\overline{u_j}$ 并对 $0\le j<n$ 求和。右边为实数。因 $\operatorname{Im}\lambda\ne0$，
$$
      |z|\sum_{j<n}(j+A)|u_j|^2=\sum_{j<n}(j+B)|u_j|^2 .
$$
若 $A>C/2$，左边除去 $|z|$ 的和为正，右边和严格小于它，不必要求 $B$ 为正。故 $|z|<1$。若 $A<C/2$，交换参数并取倒数，得到 $|z|>1$。相等时模为一。这重得 [G4236](../axis-contact-20261230/modulus70.md) 和 [G4240](../axis-contact-20261230/separate70.md) 的非实平方根分支。
