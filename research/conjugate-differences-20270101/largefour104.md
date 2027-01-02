# 大中心尚需保留第一个幂和

## G7006a　第三次计算中心高度

在 G7004 后的简单行只余 $J=e+4,\ e\ge7,\ e\equiv1\bmod3$。图及面积仍同 G7004。由 G7003 和分离面中央项的指数，
$$
      \theta=\frac{e(2e+7)}{3(S(e+4)-1)},\qquad
      \lambda=2e-3S\theta=\frac{e-3\theta}{e+4}.
$$
最后的分子为 $e-3\theta$，因为此时只有 $e$ 个非零简单方向。由 $S\ge e+2$ 有 $0<3\theta<2$，从而 $e\lambda>e(e-2)/(e+4)>2$。但 $e\lambda<e<B-e$，不足以直接使用 [G6862](../simple-directions-20270101/mixedcriterion103.md) 的充分条件。

## G7006b　保留下次除法所需的余项

令 $b=-w^{-a}\beta(w^{-3})$，取一般 $P=u$ 的全部根 $z_\nu$，令 $S_i=\sum z_\nu^{ie}/(ep)$，$i=1,2$。有 $C=1$，由原线和旋转，$e$ 个圆盘以 $\zeta^j b$ 为中心，半径 $O(w^{1-B})$。所以
$$
     S_1=b^e+O(w^{-e\lambda}),\qquad
                     S_2=b^{2e}+O(w^{-4}) .
$$
取 $A_1=-S_1,\ C_1=(S_1^2-S_2)/2$，可得
$$
   \deg C_1\le e(1-\lambda),\qquad
                   b^{2e}+A_1 b^e+C_1=O(w^{-4}) .
$$
这是 [G6873](../simple-directions-20270101/defect103.md) 的误差平方在本行的版本。下一步须检验 $z^4(z^{2e}+A_1z^e+C_1)$ 的最高权并列。仅凭误差公式尚不能推得 $3k=e$。
