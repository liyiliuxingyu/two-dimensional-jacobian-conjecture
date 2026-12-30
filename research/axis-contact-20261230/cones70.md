# 从每一次变换直接验证覆盖上的二次项

## G4218a　三重及以上的根

核对 [G4196](../mixed-cubic-20261230/nondegenerate69.md)。取初始真轴上的重根 $c$，重数 $m\ge2$。用 [G4195](../mixed-cubic-20261230/singcover69.md) 的覆盖写 $u_0=\xi^m,\ S_0=\eta^m$，$z_0=f_0-c$ 的最低项是 $\lambda\xi\eta$，其中 $\lambda\ne0$。每次平移都以相应重根重新定中心。当 $m\ge3$，由 [G4203](../mixed-cubic-20261230/tangentmaps69.md)，$u,S$ 的线性部保持原值，$z$ 的线性部仅增添二者的线性组合。极大理想的平方拉回后至少四阶。故 $W=fu^2+\beta u$ 在覆盖上没有二次项，$V=f-C(W)$ 的二次项即 $\lambda\xi\eta$。

## G4218b　二重根

此时 $A=[z_0^2]D_0(c+z_0)$，有 $A\lambda^2=1$。将三个生成元在覆盖上的二次项写为
$$
                   (A x^2,xy,y^2),\qquad (x,y)=(\lambda\xi,\eta).
$$
每一步按 [G4205](../mixed-cubic-20261230/doublenodes69.md) 对线性式 $x,y$ 作行列式一的剪切，两式始终独立。末端 $V$ 的二次项为
$$
                            x\big(y-\beta C'(0)A x\big).
$$
两因子线性独立，所以二次项非退化。此证法直接跟踪变换，不需要将两个乘积图的切锥事先识别。此处 $a\ge m\ge2$，故全串没有一次分母的交换。
