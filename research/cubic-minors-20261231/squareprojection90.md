# 不交换极限的投影复核

## G5812a　商环中的有限恒等式

沿 [G5759](../trace-interpolation-20261231/polaralgebra89.md)，$J=F_Y,\ W=Y-CX$。记 $A=B'/B,\ E=C'JX-1$，此处 $B$ 是 [G5757](../trace-interpolation-20261231/polarsetup89.md) 的多项式。恒有
$$
 \frac{(B'J+E)^2}{B-W}
     =\frac{(B')^2}B J^2+A^2WJ^2+2AJE
                         +\frac{(AJW+E)^2}{B-W}.
$$
在张到 $\mathbb C(T)$ 的相切代数上，$B-W$ 是单位，因为再商它给出的最小方程与其偏导在该域互素。乘回两个分母即可检查恒等式。由 G5810 左边乘 [G5757](../trace-interpolation-20261231/polarsetup89.md) 的 $H$ 后在原自由模内。

## G5812b　哪些项一定会被消去

[G5787](../trace-interpolation-20261231/universalpull89.md) 的每个行 $L$ 消去 $J$ 和全部 $J^2$ 乘总次数至多二的 $X,Y$ 多项式，因此恰好消去前三项，也消去 $(AJW+E)^2$ 中的平方部分。后者指 $(AJW+C'JX)^2$。剩下
$$
          L((AJW+E)^2)=-2A L(JW)-2C'L(JX)
$$
因 $L(1)=0$。逐行代值得 $(CA-C')/4,\ A/4,\ 0$。这一步允许 $C'$ 恒零。它只核对投影的使用，消去输入的具体行仍须由 [G5792](../trace-interpolation-20261231/independentend89.md) 的计算取得。
