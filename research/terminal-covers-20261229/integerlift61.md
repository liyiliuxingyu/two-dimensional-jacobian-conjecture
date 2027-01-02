# 三条平行支撑何时可用旧直线关系

## G3515a　先验整除是必要的步骤

回到 (3512)，现设 $\sigma\ne0$。若 $w\notin K$，则 $S$ 为非常值，否则由 G3508b 可还原 $w$。若 $\sigma\mid h$ 且 $\sigma\mid j$，写
$$
            X=X_0 S^{h/\sigma},\qquad
            Y=Y_0 S^{j/\sigma}.
$$
此时 $X_0,Y_0$ 是两个指数方向独立的目标 Laurent 单项式乘常数。式 (3512) 给出 $1,X_0,Y_0$ 在 $\mathbb C(S)$ 上的非零线性关系。若使用 [G3263](../contracted-lines-20261229/signedtheorem58.md) 的手写结论，则 $S\in K$，再由 G3508b 得 $w\in K$。这条归约以 G3263 为前提，不能据此声称已对该长篇分类作了独立复核。

更一般地，以 $S=P^aQ^b w^\sigma$ 记指数，常数略。若
$$
         \sigma\mid ah,\ bh,\ aj,\ bj ,
$$
令 $d=\gcd(\sigma,h,j)>0$，则 $\sigma/d$ 同时整除 $a,b$。这是由 $\sigma,h,j$ 的整数线性组合等于 $d$ 得出的。因此可令
$$
        S_0=P^{ad/\sigma}Q^{bd/\sigma} w^d,\qquad S=S_0^{\sigma/d},
$$
再将 $X,Y$ 中的 $S_0^{h/d},S_0^{j/d}$ 提出，用相同归约。所有被省略常数都可选择相应复数根。

## G3515b　不足之处

上述四个整除式不随用 $P^rQ^s$ 乘 $w$ 而改变。若不成立，直接把 $S$ 当新参数并提出分数幂，可能同时离开 $K$ 和 $L$。这类开根不能由 G3263 或 G3508b 自动许可。
