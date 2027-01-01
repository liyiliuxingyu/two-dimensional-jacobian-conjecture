# 任意多个简单方向的除法坐标

## G6858a　不规定旋转群

令 $n,d$ 为正整数，$B=n+d$。取总次数 $n$ 的多项式 $F(w,z)$，它的最高齐次式满足
$$
              F_n(w,z)=\prod_{i=1}^n(z-\gamma_i w),
$$
其中各 $\gamma_i$ 非零且互不相同。它关于 $w$ 的次数为 $n$，首项系数为非零常数。定义 $W=z^d F$。任意 $R\in\mathbb C[w,z]$ 有唯一表示
$$
                   R=\sum_{0\le i<n,\ b\ge0}
                            w^i F(w,z)^b c_{ib}(z),
                  \qquad c_{ib}\in\mathbb C[z].
$$
求和仅有限项非零。关于 $w$ 反复首一除法即得存在性，$w$ 次数 $i+nb$ 互异给唯一性。

## G6858b　固定自由辅助值的提升

置 $X=w/z,\ L=1/z$，有 $L^n F(X/L,1/L)=L^B W$。在 $\mathbb C(W)$ 上的 $L=0$ 处，根为 $X=\gamma_i^{-1}$，各有唯一形式提升。把超越参数 $W$ 视为系数。若 $R$ 在每条提升上有界，按最大的 $i+\deg c_{ib}-db$ 比较，恰如 G6857 可知
$$
                   c_{ib}\ne0\quad\Longrightarrow\quad
                          i+\deg c_{ib}\le db .
$$
反向也成立。这里需要的只是 $n$ 个值互异，未要求它们是一个循环群轨道。
