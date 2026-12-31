# 循环旋转把无分歧补轴送回来

## G6516a　跟踪中心竖线

在 G6504 的构造中，令 $\zeta^a=1$。保持 $t,w$ 的自同构在平面有理坐标中为
$$
        X'=\zeta X,\qquad
        Y'=\zeta^{-1}
            \left(Y+\frac{\beta(X)-\beta(\zeta X)}{C X^{2a+1}}\right),
                     \qquad C=-1/(6aJ).
$$
这是 G6505 中间循环层的换片，故也保持目标。取 $\zeta$ 为本原 $a$ 次根，因 $1\le s<a$，有 $\zeta^{a+s}\ne1$。由 G6503，$\beta(X)-\beta(\zeta X)$ 的阶恰为 $a+s$。

## G6516b　极阶可以减小

按原线 $X=0$ 取赋值，此时
$$
                  \operatorname{ord}X'=1,\qquad
                 -\operatorname{ord}Y'=a+1-s .
$$
换片保持有限正规化和目标映射，故原线的像给另一条无分歧补轴。也可直接用 [G346](../contact-20261220/symmetry20.md) 识别。新短边变量正是 $Y$，长边变量是 $X$。因此在相同 $p,q$ 下，由任意一组输入 $(a,s)$ 必能得到
$$
                       (a',s')=(a+1-s,1).
$$
新的极阶满足 $2\le a'\le a$。当 $s>1$ 时严格减小，$s=1$ 时不减小。不能据此作无穷严格下降。
