# 雅可比原函数的高阶相等

## G2183a　沿固定第一坐标积分

定义实际的多项式
$$
                  I(L,w)=\int_0^L (R(s)+s^N w)^n\,ds .
$$
令 $w_0=-\Phi(t),\ L_0=1/t$。在满足 $w=w_0$ 的普通近支上，有
$$
      \boxed{\quad \operatorname{ord}_{1/t}
          \big[I(L,w_0)-I(L_0,w_0)\big]\ge H_X+1 .\quad}       \tag{2183}
$$
证明如下。置 $u=1/t$，$L=u\xi$，$W=u^N w$，$W_0=-R(u)$。写
$$
          \widehat X(\xi,W)=u^{Np}X(u\xi,u^{-N}W)
                  =P_u(W)+u^{H_X}E(\xi,W,u).
$$
$P_u=u^{Np}X(0,u^{-N}W)$，$E$ 为多项式。$P_u'(W_0)$ 为单位。解 $\widehat X(\xi,W)=\widehat X(1,W_0)$ 取常数项 $-\alpha$，于是
$$
    W=W_0+O(u^{H_X}),\qquad
      \partial_W\widehat X(\xi,W)=P_u'(W_0)+O(u^{H_X}).
$$
两式在 $\mathbb C[\xi][[u]]$ 成立，由逐阶隐函数求解得到。这里不能把 $P_u'(W_0)$ 中的正次 $u$ 项扔掉，因为它们可能早于 $H_X$。

## G2183b　端点取同一 $w$

在这条形式解上，由雅可比恒等式
$$
      \left.\frac{dY}{d\xi}\right|_X
          =-\epsilon\, u^{1+N(p-1)}
                  \frac{(R(u\xi)+\xi^N W)^n}
                       {\partial_W\widehat X(\xi,W)} .
$$
从 $\xi=1$ 到 $\xi=L/u$ 逐项作多项式积分。终点为有界幂级数，且 $W=W_0$ 在首尾都成立，终点用给定解和隐函数唯一性。两个 $Y$ 也相同。约去公共因子，再乘 $P_u'(W_0)$，得
$$
        \int_1^{L/u}(R(u\xi)+\xi^N W_0)^n\,d\xi=O(u^{H_X}).
$$
乘 $u$ 即得 (2183)。互换两个目标还能把 $H_X$ 换成 $H_*=\max(H_X,H_Y)$。此论证用的是形式积分，不要求存在一条实际路径使 $w$ 在途中保持常数。
