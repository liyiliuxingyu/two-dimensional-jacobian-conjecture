# 水平线族的无穷远展开

## G1234a　先沿一条射线反演

在 (1220)、(1229) 下把 $P$ 乘常数使 $\gamma=1$，仍以 $K$ 记雅可比。在 $y\ne0$ 的小圆盘固定 $y^{1/a}$，按 $P=t^a$ 求解
$$
       x=x(t,y)=t y^{-b/a}+m(y)+O(t^{-1}),\qquad
                 Q(x(t,y),y)=\sum_j h_j(y)t^j .              \tag{1234}
$$
这是 $t=\infty$ 处的收敛 Laurent 展开。把 $x=t y^{-b/a}z$ 代回，在 $t^{-1}=0,z=1$ 用隐函数定理即可。其余分支以 $t\mapsto\epsilon t,\epsilon^a=1$ 得到。

固定 $t$ 对 $y$ 微分，由行列式
$$
       \partial_y Q(x(t,y),y)=\frac{K}{a t^{a-1}}\partial_t x .
$$
所以 $j>1-a$ 的 $h_j$ 全是常数，并且
$$
            h_{1-a}=\frac K{a-b}y^{(a-b)/a},\qquad
                           h_{-a}\text{ 是常数}.               \tag{1234a}
$$

## G1234b　积分常数的核验

反演中 $t^j$ 的系数属于 $y^{-bj/a}\mathbb C[y,y^{-1}]$。的确改用 $w=t y^{-b/a}$，除以 $y^b$ 后的首一方程以 $w^a$ 为右端，在 $w=\infty$ 上逐项求解只用 Laurent 多项式。这也证明 (1234) 的所有比较均可在同一个分数幂环完成。由于 $a$ 不整除 $b(1-a)$，该次不允许额外常数。$h_{-a}$ 的导数为零源于 $x$ 的常数项在 $\partial_t x$ 中消失。
