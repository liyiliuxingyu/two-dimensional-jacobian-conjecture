# 先把第二个目标值作为独立参数

## G5132a　选取外侧开根

取 $t$ 为偶数。令
$$
       x=T^{-N/t},\quad w=W/x,\quad
           Y=\frac{\xi}{\nu T^s},\quad p=\frac{U}{R_0\nu^3 T^{3s}},
$$
其中 $\xi=\sqrt A(X-B)$，此处 $p$ 是临时参数，$Y$ 为无量纲变量。固定 $V=a T^N$，有 $T^s=x^{-t/2}$。由 [G5062](../ramification-traces-20261230/halfpower80.md)，外侧方程可写成
$$
  x^t F(w)=a(1-Y^2),\qquad
          p=L(Y)+O(x^{d_0}),\qquad L(Y)=(3Y-Y^3)/2 .
$$
第二式先用第一式消去 $F$。具体而言，$e(w),K(w),v/A,R-R_0$ 四个修正分别至少从 $x^{d_0},x^{2d_0},x^{3d_0},x^{4d_0}$ 开始。此处 $e(w)$ 为 [G4957](../shift-relations-20261230/centerreview79.md) 的常数项函数。

## G5132b　外侧首根依赖于 $p$

以 $p-1$ 为形式变量，先在 $x=0$ 解
$$
     L(y(p))=p,\quad y(1)=-2,\qquad
         W(p)^t=a(1-y(p)^2)/F_t,\quad W(1)=W_* .
$$
两个导数都可逆，每个首根 $\zeta^i W(p)$ 唯一提升为 $W_i(x,p)$。故 $w_i=x^{-1}W_i(x,p)$。

实际代入的参数是
$$
   p_{\rm act}=p_0(T)+O(b^{3-20s}),\qquad
    p_0(T)=\frac{\Psi(T)}{R_0\nu^3T^{3s}}
             =1+p_1 T^{-\mu}+O(T^{-\mu-1}) .
$$
[G5073](../ramification-traces-20261230/leadingpsi80.md) 给 $p_1\ne0$。在单独对 $x$ 展开时仍必须保持 $p$ 独立。
