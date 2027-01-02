# 第三行保留一个有理函数

## G7840a　约化切线上的行列式

改设雅可比为 $X^2 J_2(s)+O(X^3)$，轴像非常值，$J_2$ 是非零常数。取 [G7829](polynomialfield115.md) 的最小共同参数 $\theta$，仍用 [G7830](gcdpair115.md) 的 $P,Q,D,p,q,C$。令
$$
   T=pV-qU,\qquad
   H(t)=\frac{P(t)Q'(t)-Q(t)P'(t)}{2D(t)} .
$$
由 [G7831](ramifier115.md) 的一次行此时为零，约去非零的 $\theta'$，得到 $T=C^2H(\theta)$。可以有 $C=0$，这个恒等式无需先除以 $C$。

## G7840b　算到二次行再取值

记 $F_3,G_3$ 为两目标的 $X^3$ 系数。直接计算
$$
  J_2= AV'-BU'+2UB'-2VA'+3F_3g'-3G_3 f'.
$$
若 $\theta'(\alpha)=0$，则 $p',q',f',g'$ 在 $\alpha$ 都为零。代入 $A=Cp,B=Cq$，得
$$
             J_2(\alpha)=(CT'-2C'T)(\alpha).
$$
即使 $H$ 在 $\theta(\alpha)$ 有极点，上式仍只用多项式求值。不能先把 $H'(\theta)\theta'$ 当成临界点处的零。
