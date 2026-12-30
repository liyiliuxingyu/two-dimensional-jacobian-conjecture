# 为截断卷积选择范数

## G4812a　一个额外的跳跃位置

在 $x^{m+1}=0$ 下取 $m=M$ 或 $m=M-N$。置 $\rho=\exp(-K/q)$，$K\ge1$。对 $A=\sum_{k=0}^m A_k x^k$ 定义
$$
\begin{aligned}
    S(A)&=\sum_{k=0}^m\rho^k|A_k|,\qquad
    B(A)=\max_{1\le k\le m}\rho^k |A_k|,\\
    E(A)&=\max_{\substack{2\le k\le m\\ k\ne D}}\rho^k|A_k-A_{k-1}|,\qquad
    \|A\|= S(A)+\delta q B(A)+\tfrac14\delta^2 q^2 E(A).
\end{aligned}
$$
空最大值取零，$0<\delta\le1$。$B(A)$ 只计非常数项，此处与输入多项式 $B$ 分开。$E$ 特别跳过 $1,D$，这两处允许较大差分。

## G4812b　乘积的前两项

由卷积直接有 $S(AB)\le S(A)S(B)$，以及
$$
      B(AB)\le |A_0|B(B)+ B(A)S(B) .
$$
后式将 $A_0$ 的一项单列。对乘积的差分也需单列常数，因为若用普通最大范数控制右端，会把一个 $q^{-2}$ 的界放大成 $q^{-1}$。

高次截断到低次时范数不增。取 $K,\delta$ 后，普通系数绝对值之和至多为 $e^{KR}\|A\|$。
