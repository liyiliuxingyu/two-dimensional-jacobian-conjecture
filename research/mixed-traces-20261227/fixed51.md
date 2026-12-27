# 在前若干层上确实可以固定 w

## G2262a　固定的精度

保留 G2249 的旋转符号，记 $B=\lfloor(H_0-1)/N\rfloor$。由 G2256 得
$$
       V=1+O(w^{-B-1}),\qquad T'=a_0 T+O(w^{-1}).
$$
在 $\mathbb C(T)[[1/w]]$ 中定义
$$
    \mathcal I(T,w)=
          \int_0^{1/T}\big(R(x)/w+x^N\big)^n\,dx .
$$
于是
$$
       \mathcal I_T=-T^{-K-1}(1+\Phi(T)/w)^n,\qquad
                 [w^0]\mathcal I=T^{-K}/K .
$$
本原函数的下限固定为零。因为两个目标同时保持，且它们在 $T,w$ 中的行列式为 $\epsilon w^n\mathcal I_T$，可对 (2254) 取外积，得到
$$
                (w')^n d\mathcal I(T',w')\wedge dw'
                              =w^n d\mathcal I(T,w)\wedge dw .
$$
形式微分在这里是合法的，所有式子都可按 $1/w$ 逐项比较。

## G2262b　消去可能的积分常数

$w'_w=1+O(w^{-B-1}),\ w'_T=O(w^{-B})$。又 $\partial_w(\mathcal I(T',w'))=O(w^{-2})$。因此上式给
$$
      \mathcal I(T',w')-\mathcal I(T,w)
                        =\sum_{j=0}^B c_j w^{-j}+O(w^{-B-1})
$$
其中 $c_j\in\mathbb C$。迭代 $s$ 次，左侧望远镜求和为零，由 G2254 的有限阶；右侧在所示精度内相加为 $s$ 倍，因为 $w'/w=1+O(w^{-B-1})$。故全部 $c_j=0$。把第一项的 $w'$ 换回 $w$ 也不影响这些层，遂得
$$
             \boxed{\quad
          \mathcal I(T',w)=\mathcal I(T,w)+O(w^{-B-1}).
                     \quad}                                  \tag{2262}
$$
这并不使 $w$ 在整个形式换元下固定。
