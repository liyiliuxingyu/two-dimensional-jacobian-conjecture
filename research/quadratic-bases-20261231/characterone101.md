# 一个赋值迫使所有非一次特征消失

## G6729a　把面积写成循环基下的微分方程

先令 $A$ 非常数。取 $\lambda^a=-C$，置 $r=\lambda(w-\beta)$，$\mathcal E=\mathbb C(T,\lambda)$。则
$$
                  z=A-r^a,\qquad
            du\wedge dz=\lambda^{-1}dr\wedge dT.
$$
在 $\mathcal E(z)$ 上 $r$ 的次数为 $a$，因为 $A-z$ 对 $z=A$ 有一阶零点。唯一地写 $u=\sum_{i=0}^{a-1} f_i r^i$，$f_i\in\mathcal E(z)$。迹为零给 $f_0=0$。固定 $z$ 的导数满足
$$
       \partial_T^\circ r=\frac{A'r}{a(A-z)},\qquad
            \partial_T^\circ u=\frac{r}{a\lambda(A-z)} .
$$

## G6729b　非一次项的常数域障碍

对 $2\le i<a$，比较系数得
$$
                \partial_T^\circ\big(f_i^a(A-z)^i\big)=0 .
$$
$\mathcal E(z)$ 的导数常数域为 $\mathbb C(z)$。可将有理函数写成互素多项式比且分母首一，导数为零迫使分母整除自身导数，继而分母和分子各系数都是常数。若 $f_i\ne0$，上式中的量在 $z=A$ 的阶模 $a$ 为 $i$，却也必须为零阶，因为 $A$ 在 $\mathbb C$ 上超越。故
$$
                 u=r f_1,\qquad u(\zeta r)=\zeta u(r)
                          \quad(\zeta^a=1).
$$
这一推理只需 $A$ 非常数，不需要 $A$ 在有限处无极。
