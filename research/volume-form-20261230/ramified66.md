# 换一个方向研究任意次数

## G3929a　取唯一分歧的短截面

现在撤去 $b=1$，不再使用 G3913 的符号。回到 G3888 和 [G3819](../double-model-20261230/coefficient65.md)–[G3822](../double-model-20261230/branchpoint65.md)，假定有一条短截面 $S_0$，且 $h$ 在其上常值为 $c_*$，$W=h-c_*$ 的水平零阶为 $\rho=2$。于是只有这一条短截面。记
$$
       z^2=W D_1(V,W),\qquad
          C(V)=D_1(V,0),\qquad b=\deg C=\deg_V D_1 .
$$
调整 $z$ 常数后 $D_1$ 可取为关于 $V$ 的首一多项式。因 [G3813](../double-model-20261230/top65.md) 给 $D$ 的 $V^b$ 系数中 $h$ 的次数为一，且 $D$ 含因子 $W$。记 $P(V)$ 为短截面 $W$ 的首系数，作常数缩放使首一。对各根 $a$，
$$
  k_a=\operatorname{ord}_a P,\quad c_a=\operatorname{ord}_a C,
    \quad\deg P=M,\quad
             c_a\equiv k_a\bmod2,\qquad 2\nu_a=k_a-c_a .
$$

## G3929b　两个新符号不能混同

所有 $C$ 根都是 $P$ 根。每个 $P$ 根在 $V=a$ 上有唯一通过短截面的收缩分量，记为 $E_a$。$\nu_a$ 是 $\eta=dV\wedge dW/z$ 沿 $E_a$ 的阶。$k_a$ 是 $W$ 沿该曲线的阶。$V-a$ 的阶仍为一。

本组不要求 $\nu_a\ge0$，也不先假设 $\sum\nu_a$ 的符号。接下来将证明一个对所有这些符号同时有效的有限模型。
