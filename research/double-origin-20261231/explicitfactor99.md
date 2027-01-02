# 伴随分量的方程和不可约性

## G6549a　提取实际极分母

保持 $\lambda\ne0$。有
$$
 \begin{aligned}
        J_0&=(\lambda-w)\big(D(\lambda+w)-2\big)
                =-c X^{-2a}G,\\
        G&=(2\lambda X^a+c)\big(\gamma(X)+C_*X^{a+1}y\big)^2-2X^a .
 \end{aligned}
$$
故 G6545 的 $a$ 号系数为 $-2X^{2a}(\lambda z^2-1)/G$。在 $\mathbb C(X)[y]$ 中分子与 $G$ 无公共因子，因为同时满足 $\lambda z^2=1$ 和 $G=0$ 将迫使 $c=0$。$G$ 的纯横向因子只能是 $X$，因为 $2\lambda X^a+c=0$ 时 $G=-2X^a\ne0$。

记 $\delta=\operatorname{ord}_{X=0}G$，即把 $y$ 看作一般值。由 [G6338](../conjugate-traces-20261231/noverticalline96.md)，实际极分母没有纯横向因子。因此它相差常数等于
$$
                            \Delta_F=G/X^\delta .
$$

## G6549b　为什么只有一个因子

换回 $\mathbb C(X)$ 上的一次纵坐标 $z$，方程为
$$
                     z^2=\frac{2X^a}{2\lambda X^a+c}.
$$
右侧有简单极点，不能是平方，故二次式不可约。去掉内容后由 Gauss 引理在 $\mathbb C[X,y]$ 中仍不可约。$\Delta_F$ 是一条实际伴随曲线。G6546 的另一组根用的是两个横坐标，给出的费马曲线一般与它不同。
