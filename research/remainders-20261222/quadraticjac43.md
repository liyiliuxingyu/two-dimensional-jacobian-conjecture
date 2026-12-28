# 带二次行列式的九次与六次

## G1575a　一个独立的非存在命题

设 $P,Q\in\mathbb C[T,w]$，分别取 $n=3,2$，各满足下列条件
$$
 \begin{gathered}
 T^i w^j:\qquad i+j\le 8n,\qquad 2i-j\le n,\\
 \text{最高总次式}\quad\big(w^5 T^2(T-\alpha w)\big)^n,\qquad
       [P,Q]_{T,w}=\lambda(T^2+\gamma w+\delta),\qquad
                           \alpha\lambda\gamma\ne0 .
 \end{gathered}                                                \tag{1575}
$$
以下证明这样的多项式不存在。两界给 $i\le3n$，且 $i=3n$ 时只有 $j=5n$。在 $w\to\infty$ 用 $T$ 为根变量，以 $w^5T^3$ 为开根首项，记
$$
       W=[\sqrt Q]_{\ge0,T},\quad
           R=Q-W^2,\qquad I=[T^{-1}]\sqrt Q .
$$
各系数在 $\mathbb C[w,w^{-1}]$ 中。符号 $O(w^a)$ 以下总标明对应端点。

## G1575b　无穷端只含有界组

取 $Q-v$ 的根。开始 $T$ 的尺度为一，两个方向零和 $\alpha$ 的质量为二和一，归一极阶八。自此每个子组质量至多二。两方向均可用 G277 的同一分裂过程。具体地，在 $T=b(w)+w^\rho \xi$，$\rho\le1$，$\deg_w b\le1$，外积宽度至多 $3+\rho$。每个目标的极阶在 $-3\le\rho\le1$ 至少为
$$
                  n\{8-2(1-\rho)\}=2n(3+\rho) .
$$
这可分别分解两目标的根，因各方向内至多 $2n$ 个，外方向距离的极阶是一。故 $\rho>-3$ 时两极阶之和严格大于宽度。$\rho=-3$ 时在零方向 $\deg_w b<1$，宽度严格负，在 $\alpha$ 方向用质量一得归一极阶至少四。更小尺度上一律宽度严格负。

因此沿 $Q-v$ 的根到达 $E=0$ 前，两目标的最高幂一直共底，所需的有界组均停在 $\rho_i\le-3$。这里的 $v$ 是一般值，负一次系数与 $W$ 均不改变。在 $T=w x$、$x$ 自由时，按 G276c 与 (1533) 得
$$
       I=O(w^{-3}),\qquad \sqrt Q-W=O(w^{-4}),\qquad
          R(w x,w)=O(w^4),\qquad w\longrightarrow\infty .
                                                               \tag{1575a}
$$
把 $Q-v$ 改回 $Q$ 时开根误差只有 $O(w^{-8})$。
