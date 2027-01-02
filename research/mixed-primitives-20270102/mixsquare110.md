# 短边九的分子和误差都是多项式

## G7423a　第四项的简单极已被消去

沿 [G7422](singlelow110.md)，$\lfloor4d_a\rfloor=2$，$j_a=1$。所以 $N a_4$ 在零点至多简单极，$W$ 在此无极点。由 [G7414](orderatroot110.md)、[G7417](cancelpair110.md) 有
$$
                 Q\in\mathbb C[x],\qquad \deg Q\le D+1 .
$$
同时 $C$ 至多在零有简单极，$P=xC$ 为多项式且 $\deg P\le2D+1$。把 $Q$ 除以 $\eta_0$ 记作 $Q_0$。[G7419](rootratio110.md) 给每个 $c\in I$
$$
                    Q_0(c)=c\lambda_c,\qquad P(c)=c\lambda_c^2 .
$$
由于高低两个根集不交，$c\ne0$。

## G7423b　重作平方比较

于是 $h\mid Q_0^2-xP$，后者次数至多 $2D+2$。若 $R>2D+2$，即有 $Q_0^2=xP$。因此 $Q_0=x L$，$P=xL^2$，$\deg L\le D$，并且 $L(c)=\lambda_c$。这一证明不用在有理函数域内判断二次式是否开方。见 [Lean 文件](MixedPrimitives.lean) 中的 $\mathrm{mixedSection}$。

$D=(R-1)/3$ 是非负整数，所以这种严格不等式还强迫 $R\ge2$。由 [G7421](cubicspecial110.md) 的截面矛盾，故 $R\le2D+2$。
