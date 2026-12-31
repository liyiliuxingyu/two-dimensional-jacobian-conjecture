# 由两个整扩张复核前卷的输入

## G5961a　小坐标的系数为何唯一

沿 [G5876](../cubic-minors-20261231/leastdegree90.md) 取最高坐标 $U$、另一坐标 $V$，参数为 $u$。已得次数为 $q$ 的 $t$，且 $V=R(t)$，$\mathbb C[U,V]=\mathbb C[U,t]$。[G5877](../cubic-minors-20261231/baseverify90.md) 的近似根 $K$ 对 $U$ 的首项是非零常数乘 $U^q$，因最高权部是 $V^p-\lambda U^q$。其余项不可能含 $V^b U^q,\ b>0$。令 $K(U,V)=S(t)$。取 $A=\mathbb C[R,S]$，则
$$
        \mathbb C[U,t]=A[U]=\bigoplus_{i=0}^{q-1} A U^i .
$$
第一等号用双向包含，第二等号的生成由首一除法，直和性用 $\mathbb C(t,U)=\mathbb C(u)$ 和 $[\mathbb C(u):\mathbb C(t)]=q$。在较大的 $\mathbb C(t)$ 上读出 $t$ 的坐标只有常数列，故 $t\in A$。不需假设 $A$ 整闭。

## G5961b　临界商保留多重结构

把较低坐标改记为 $x$，较高坐标为 $z$。对 $\Psi(z,t)=K(R(t),z)-S(t)$，有 $\deg_z\Psi=q$，它是首一最小方程。[G5810](../cubic-minors-20261231/conductor90.md) 取能使 $t'(u)\mid H(t(u))$ 的多项式 $H$，就给
$$
              H(t)\Psi_t^2\in(\Psi,\Psi_z).
$$
可取每个有限临界值一次的乘积，因为局部次数为 $k$ 时导数阶为 $k-1$。加变量 $x$ 和关系 $x=R(t)$ 便得到 [G5845](../cubic-minors-20261231/pullbackpolar90.md) 的整除，整个推导在商环内，未以约化零点代替理想。
