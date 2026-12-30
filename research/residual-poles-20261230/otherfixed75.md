# 当新坐标变号时，固定线迫使原低次为二

## G4677a　只剩一条固定曲线

先取 $\chi=-1$，此时 $w'=-w,\ S'=-S-A(w)$。固定曲线只有 $\mathcal L$，其平面坐标为 $x$。在此线上除 $x=0$ 外 $dV\wedge dU$ 非零。由 $V$ 不变，在法向反号的方向 $dV$ 为零。更精确地，将外积式限制系数到 $b=0$，
$$
           V_x(0,x)U_b(0,x)-V_b(0,x)U_x(0,x)=c x
$$
其中参数次序记作 $(b,x)$，$c\ne0$。对合沿该线的切矩阵形如 $(\delta b,\delta x)\mapsto(-\delta b,\delta x+\lambda(x)\delta b)$，$\lambda$ 为多项式，故 $2V_b=\lambda V_x$。于是 $V_x|_{\mathcal L}$ 整除 $x$，有 $\deg V|_{\mathcal L}\le2$。

## G4677b　读出整个二次方程

由 [G4053](../punctured-chart-20261230/linebudget68.md)，$\deg V|_{\mathcal L}=q_0 b_{\mathcal L}$，$q_0>1$。故 $q_0=2,\ b_{\mathcal L}=1$。[G3929](../volume-form-20261230/ramified66.md) 的 $D_1(V,W)$ 在 $W\ne0$ 的每个不可约分量都给一条固定曲线，且没有仅在 $W=0$ 的因子，因为关于 $V$ 首一。故只有这一条一次因子，结合 [G3933](../volume-form-20261230/exactdegree66.md) 得
$$
                z_0^2=W H_0,\qquad H_0=V-G(W),
                                      \qquad \deg G=2 .
$$
这里 $z_0$ 为反不变函数，$\mathbb C(Z)=\mathbb C(W,V,z_0)$。
