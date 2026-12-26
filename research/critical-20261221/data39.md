# 从多个高重底值重新出发

## G1161a　多项式输入

以下在复数域工作。先把 [G905](../single-20261221/many35.md)、[G976](../lines-20261221/axis36.md) 的输入写成一个独立的代数问题。设 $u\ge2,\ h\ge1,\ c\ge3,\ p>q>1$ 都是整数。取
$$
 B=cu=k+1,\quad M=uh,\quad F(t)=\prod_{b\in\Gamma}(t-b),
 \qquad |\Gamma|=M,\qquad e=kh-1 .
$$
两个首一多项式 $\Phi,\Psi\in\mathbb C[t,z]$ 的纵次数分别为 $qB,pB$。对任何 $j\ge0$，其降 $j$ 次的系数关于 $t$ 的次数至多 $hj$。令
$$
     U=F^{-cq}\Phi,\qquad V=F^{-cp}\Psi,\qquad
            U_t V_z-U_z V_t=\kappa F^{-c},\qquad\kappa\ne0 .
                                                               \tag{1161}
$$
这里 (1161) 最后一式为假设。在前卷的几何模型里，$z=F^c(y-\bar y)$，由原坐标 $t,y$ 中的常雅可比即得。

## G1161b　两组根的宽度

在每个 $b$ 处记 $f=t-b$。存在相同的两个中心 $\alpha_b(f),\beta_b(f)\in\mathbb C[[f]]$，常数项不同。对 $(\Phi,q)$ 和 $(\Psi,p)$ 同时假设
- 次数为 $aB$ 的多项式有 $a$ 个根到 $\alpha_b$ 的差阶至少 $c$；
- 另 $ka$ 个根到 $\beta_b$ 的差阶至少 $\delta$，其中 $k\delta=c-\mu,\ 0<\mu\le1/u$。

根按重数在 Puiseux 域计。故 $\delta\ge1/u,\ \delta<1$。在原模型里这是 [G889](../single-20261221/rotation35.md) 与 [G977](../lines-20261221/finite36.md) 的普通和终点两图。下文不假定 $e$ 是素数。
