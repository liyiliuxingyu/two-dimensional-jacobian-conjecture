# 二次一般水平的低次数复查

## G4484a　相对微分的比例

沿 [G4427](../coordinate-support-20261230/discriminant72.md) 至 [G4429](../coordinate-support-20261230/smallD72.md)，令
$$
      f=A b^4x^2+b^2P(b)x+g(b),\qquad Y=2Ab^2x+P(b),
      \qquad \Delta=P^2-4Ag .
$$
假设 $A g(0)\ne0$，$\Delta(0)=0,\ D_0=\deg\Delta\ge1$，$f'=D/f,\ \mathcal J=Cf^e$。在 $v=f$ 超越时，$Y^2=\Delta(b)+4Av$ 在 $b=0$ 给两个不同点。由于 $db\wedge df=b^2Y\,db\wedge dx$，相对微分为 $\gamma=db/(b^2Y)$。换 $v'=D/v$ 后
$$
                 \gamma'=-C v^{e+2}\gamma/D .
$$
这里由 $\gamma'\wedge df'=\mathcal J\gamma\wedge df$ 得到比例，先乘 $-v^2/D$，不会把 $v^{e+2}$ 换成 $v^{e-2}$。

## G4484b　一次和二次也保持点组

在 $D_0=1$ 时，无穷点处 $b,Y,db$ 的极阶是 $2,1,3$，故 $\gamma$ 有二阶零。在 $D_0=2$ 时，两无穷点上三者极阶均依次为 $1,1,2$，故各有单零。$b=0$ 两点都是二阶极。有限分歧点处 $db/Y$ 正则非零。可分别辨认两个点组，包括 $D_0=1$ 时 $b$ 的二重极。

所以 $b'/b=L(v)$，再由微分得到 $Y'/Y=-D/(C v^{e+2}L)$。比较常数与最高项给 $(e+1)D_0=2$。在剩下的一次情形，$e=1$ 且 $b'$ 沿 $f=0$ 有二阶极。若 $g$ 首一六次，$\deg P=3$，[G4429](../coordinate-support-20261230/smallD72.md) 的 $x'$ 极阶二与 $e\ge mR$ 矛盾。
