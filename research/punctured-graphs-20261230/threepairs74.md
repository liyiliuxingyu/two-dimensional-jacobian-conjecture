# 三组剩余指数和原底

## G4571a　固定线上的常数归一化

从 $A=0$ 逐点固定得 $p_0^2=\lambda,\ H(p_0)^2=\mu$。缩放 $z,v$ 使二者在此为一，仍用 $z=A^3 B+P(A)$，$P(0)=1$。于是
$$
          v=z^t+h(z)A,\qquad z'=1/z,\quad v'=1/v,\qquad
                       A'=-z^{n-t}A/v .
$$
最后一个符号由固定线的法向乘子为负一确定。记 $w=|I|\in\{0,1\}$，则 $\mathcal F$ 正比于 $A(z+1)^w$。比较拉回比中 $z$ 的指数，
$$
              e_g=t-n+w=3t-2-2n,\qquad 2t-n=2+w .
$$
$t\ge1,\ n\ge0,\ e_g>0$ 只留
$$
              (w,t,n,e_g)=(0,1,0,1),\quad
                            (1,2,1,2),\quad (1,3,3,1) .
$$

## G4571b　原底有一个非线性次数

$e_f=1$ 给 $m=R_f=1$。在 $B_f$ 一般点，$v$ 单极而 $z$ 为单位且剩余非常数，因为对合前 $z$ 在 $C_f$ 非常数。故 $A$ 单极且 $B=(z-P(A))/A^3$ 正则。$x$ 不能与 $A$ 只差仿射变换，否则 $A=0$ 为 $x$ 的竖直固定线。竖直普通线由 [G3943](../volume-form-20261230/fixed66.md) 排除，若是 $x=0$ 的真轴，则与 [G3973](../conjugate-axis-20261230/multiroot67.md) 的共轭支配性矛盾。因此由 [G4398](../coordinate-support-20261230/chains72.md)，
$$
                   x=\alpha A+P_0(B),\qquad
                       \alpha\ne0,\quad h_*=\deg P_0\ge1 .
$$
