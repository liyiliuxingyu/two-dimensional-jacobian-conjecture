# 第二层确定另一行的边值

## G4138a　只展开偶数距离

以 $\alpha=p/3,\ l=[t^{n-2}]F^{\alpha-1}$，设 $A=F^{\alpha-1}/l$。按 [G4082](../punctured-chart-20261230/jets68.md) 在零点逐层配常数，但直接以 $z=Y^{-2}$ 计偶数下降。记
$$
  J_s=\frac{1}{c_0\alpha l}[z^s]\sum_{i\ge0} c_{2i} z^i
                (F+(c+t)z)^{\alpha-2i/3},\qquad
  E_s=y_s/(c_0\alpha l)-J_s .
$$
这里只在有限层取系数。每次令 $E_s(0)=0$，若相应指数为非负整数，可先减去 $V$ 的相应幂，使 $c_{2i}=0$。由于 $h\equiv1\bmod3$，$c_4=0$。不同于 G4129，本组 $J_s$ 的下标只计偶数层，$J_1$ 就是第二次下降。

## G4138b　把误差带到边界

令 $H=1-4b$，$T=H/(2\alpha-n+1)$。据 [G4112](../punctured-chart-20261230/mixedtail68.md) 的首层计算，$L/(c_0\alpha l)=T$，$\lambda_0/(c_0\alpha l)=-3bH$。由 $E_0=O(t^{n+1})$ 和 G4135，
$$
                 E_1=-w H t^n/n+O(t^{n+1}).
$$
记 $B=c_2 F^{\alpha-2/3}/(c_0\alpha l)$。$J_1=(c+t)A+B$，由 G4137 的 $s=1$ 得
$$
                   B_n=wH/n-bc+2b,\qquad B_{n-1}=2bc-1 .
$$
这里只用 $c_4=0$ 的前提准备下一层，未设 $c_2=0$。
