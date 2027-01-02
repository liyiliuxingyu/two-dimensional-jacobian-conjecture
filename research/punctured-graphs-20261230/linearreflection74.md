# 一次投影的整条压缩线

## G4551a　只可能在同一水平

此时 $f=\alpha A+\beta g$。$\Phi$ 在环面中唯一有无限多原像的是 $(p_0,\beta p_0)$。因为从 $(g,f)$ 可恢复 $A$，在 $A\ne0$ 时亦能恢复 $B$。该点必须在倒数交换下固定，故 $\lambda=\beta p_0^2$。缩放两个函数，将它们改记为 $z=g/p_0,\ v=f/(\beta p_0)$，则
$$
         v=z+c A,\quad z'=1/v,\quad v'=1/z,\qquad
                             A'=A/(zv)
$$
其中 $c\ne0$。由外积公式及 $e_g=e_f=r-2$，
$$
                       \mathcal J=-(zv)^{r-2} .
$$
直接用 $dA\wedge dB$ 正比于 $A^{-r}dz\wedge dv$ 即可核对。权为正要求 $r\ge3$。

## G4551b　约化固定方程

在 $A=0$ 上 $z=v=1$，整条线被保持。它不能逐点固定，因横向乘子 $A'/A=1$，若切向也恒等则行列式为正一，与上式矛盾。在 $A\ne0$ 时固定点恰为 $zv=1$，且该式约化，由 $(z,v)$ 是这里的开坐标可知。

设 $j=\operatorname{ord}_{A=0}(zv-1)\ge1$。故 [G4012](../conjugate-axis-20261230/fixedfactor67.md) 的约化固定多项式 $F$ 正比于 $(zv-1)/A^j$。由
$$
          F'/F=-(zv)^{j-1},\qquad F'\mathcal J=F
$$
得 $j-1+r-2=0$，不可能。这样 $Q=0$ 的倒数交换也被排除。
