# 在长段上固定一个根

## G4839a　吸收接近一的根

现只假定 $D=o(q),\ mD\to0$，允许 $D$ 固定。在 $|x-1|=2|m|$ 上，
$$
               |m x^D|\le |m|e^{2D|m|}<2|m| .
$$
故 $H=1-x-mx^D$ 在圆内有根 $\alpha$，由 Rouché 定理可知恰有一个。$m=0$ 时直接取 $\alpha=1$。记 $\delta=1-\alpha=m\alpha^D$，则
$$
        H(\alpha x)=(1-x)\left(1+\delta\sum_{i=1}^{D-1} x^i\right),
                                 \qquad D|\delta|\to0 .
$$
长段取长度 $q$，令 $\widetilde F=F(\alpha x)=(1-x)^2 \widetilde f$。

## G4839b　只用加权绝对值和

以 G4812 的 $S$ 作为唯一范数。G4814、G4815 的算子界仍成立，此时只需各对角乘子的模一致有界、$S(U)\le1/K$。$H(\alpha x)^2/(1-x)^2$ 在此范数下趋于一，因括号中非常数部分的绝对值和趋零。

取 $K$ 充分大。沿用 G4816 的收缩证明，$S(\widetilde f-1)\le1/4$，且
$$
           S\left(\widetilde f-\sqrt{T_4(1)}\right)\to0 .
$$
确实平方之差为 $O(|\beta|+D|\delta|)$，和可逆且逆元一致有界。这里 $T_4$ 用 $H=L$ 的对角乘子，长度 $q$，平方根在常数一处展开。
