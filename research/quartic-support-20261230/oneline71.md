# 两个支撑中有一条一次图线

## G4316a　允许另外一条的次数任意

回到 G4288，假设分母有两条支撑，一条 $u$ 次数为一，另一条为 $n\ge2$。改用坐标 $x,a$，其中 $a=u+g(x)$ 为第一因子，第二因子为
$$
     f=\sum_{i=0}^{d} A_i(a)x^i,\qquad
     \deg_a f=n,\quad [a^n]f=1,\quad f(0,x)=c\ne0 .
$$
最后等式来自两曲线不相交。$d\ge1$，因 $f$ 不可约。以 $B_1,B_2$ 对应 $a,f$。记 $a'=a^\iota,\ f'=f^\iota$。这里 $n$ 只记因子次数。

## G4316b　保留投影到底坐标时的矛盾

若 $a'\in\mathbb C(a)$，对合将 $\mathbb C(a)$ 映到自身，所以 $a'$ 是一次分式。再在 $\mathbb C(a)(x)$ 上复合系数域的逆变换，得到 $z=x^\iota$ 关于 $x$ 也是一次分式。于是
$$
               \mathcal J=\frac{da'}{da}\frac{\partial z}{\partial x}
$$
关于 $x$ 或为常数，或有有限极点，违反 $\mathcal J=C a^{e_1} f^{e_2}$ 的正次数多项式性质。故 $a'$ 必含 $f$。

这一步还适用于任一平面坐标 $a$，只要 $\mathcal J$ 在另一坐标中为正次数多项式，且 $\mathbb C(a)$ 被保持。
