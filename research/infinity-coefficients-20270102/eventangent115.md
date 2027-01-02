# 每个有限分歧点只能是二重

## G7841a　确定法向系数的零阶

沿 [G7840](recursiveaxis115.md)，设 $\theta'(\alpha)=0$。若 $C(\alpha)\ne0$，则 $H(\theta)=T/C^2$ 在 $\alpha$ 正则，$H$ 在 $\theta(\alpha)$ 也正则。因此 $CT'-2C'T=C^3 H'(\theta)\theta'$ 在 $\alpha$ 为零，矛盾。

故 $C(\alpha)=0$。由 $J_2(\alpha)=-2C'(\alpha)T(\alpha)\ne0$，$C$ 在此为单零且 $T$ 为单位。这里也排除了 $C$ 恒零而 $\theta$ 有临界点的可能。

## G7841b　两次取阶

记 $\beta=\theta(\alpha)$，$e=\operatorname{ord}_{\alpha}(\theta-\beta)\ge2$。由 $T=C^2H(\theta)$，
$$
                    0=2+e\operatorname{ord}_{\beta}H .
$$
故 $e=2$，且 $\beta$ 是 $H$ 的单极点。$H$ 的分子为多项式，所以 $D(\beta)=0$。这个结论同时涉及像支的退化与参数覆盖，下一步要检查同一 $\beta$ 的其他原像。
