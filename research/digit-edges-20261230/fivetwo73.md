# 五次匹配两根时的唯一形状

## G4510a　两根在同一星点

若有多个匹配根，$ht\le5$ 强制 $h=t=2$。两个匹配根恰是该因子接触阶最小的两个，因为其余接触阶皆至少 $\alpha$。由 [G4381](../coordinate-support-20261230/localpair72.md) 两者都在星点轨道。两种旋转等频，故轨道大小为四。余根自成轨道，对应 $x$ 有单极的有限缺点。此论证在 G4504 的严格负行下复得 [G4310](../quartic-support-20261230/quintic71.md) 所需的轨道信息，无须假定只有一个分母因子。

若 $\alpha>0$，由 [G4299](../quartic-support-20261230/normalcontact71.md) 得 $3\alpha<2$，故 $\alpha=1/2$，且余根首指数 $\lambda$ 满足 $1+\max(\alpha,\lambda)<2$，即 $\lambda\le0$。此根与四根之差的极阶和 $W^0=2$，普通微分阶为 $1(2-1)-1=0$。与 [G4375](../coordinate-support-20261230/order72.md) 要求至少 $m+1$ 矛盾。

## G4510b　二次投影

负方向必为 $\alpha=-1/2$。有 $\lambda-2\ge0$ 和 $\lambda-1<2$，所以 $\lambda=2$。五个初等对称式的 $x$ 次数依次至多 $2,1,1,0,0$，首个恰为二，最后一个为非零常数。故
$$
        f=A b^4 x^2+b^2 P(b)x+D_5(b),\qquad
      \deg P\le2,\quad \deg D_5=5,\quad A D_5(0)\ne0 .
$$
星点处 $b$ 有二阶零，$x$ 有四阶极点。另一个点处 $b$ 有二阶极点，$x$ 有单极。两个点都从平面曲线删去。
