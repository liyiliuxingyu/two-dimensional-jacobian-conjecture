# 任意奇数低次目标的前 q 层

## G4267a　保留全部低权系数

回到 [G3912](../volume-form-20261230/critical66.md)、[G3906](../volume-form-20261230/shape66.md) 的一次判别式图，设 $q=2d+1\ge5$，
$$
       w=ah,\quad p=qw+dh,\quad n=2w+h+1,\quad \gcd(p,q)=1 .
$$
沿真轴去掉共同多项式 $R(W)$，其次数为 $d$。如 [G4108](../punctured-chart-20261230/branchcase68.md) 缩放并减去目标常数，置 $t=X/Y^d,\ z=Y^{-1}$。有
$$
 \begin{aligned}
   V&=Y^q D(t,z),\qquad D(t,z)=A(z)+B(z)t+b t^2,\\
   A&=1+\sum_{i=1}^{q-1} A_i z^i,\qquad
   B=1+\sum_{i=1}^{d+1} B_i z^i,\qquad B_{d+1}=\gamma .
 \end{aligned}
$$
$F=D(t,0)$ 满足 $H=1-4b,\ bH\ne0$。线性项来自 $2WR(W)Q-\beta Q$。故 $\gamma=0$ 恰当 $\beta=0$。

## G4267b　非齐次项的三处来源

写体积公式中的首一多项式为 $D_{\rm pol}(f)=f^a+d_1 f^{a-1}+\cdots$，其中 $f=bYX^2+\gamma X$ 已相应缩放。将行列式除去 $Y^{p+d}$，至 $z^q$ 为止得到
$$
        \Lambda\big(t^n+w(\gamma/b) z^{d+1}t^{n-1}
                          +h(d_1/b)z^q t^{n-2}\big) .
$$
确实 $T=aq+d$，独立项的首次下降至少为 $\min(T,\ell T-q)>q$。此处 $a=1$ 时用 $\ell\ge2$。两次线性替换的降幅 $2d+2$ 也超过 $q$。
