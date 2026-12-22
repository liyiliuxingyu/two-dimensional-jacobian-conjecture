# 光滑曲线上的充分性

## G1745a　重新求一个单位

设 $m=2$ 且 $dK+1=an$。取 $\Delta=n-2d>0$。写 $H=h(y)u(y)^{-K}$，其中 $h(y)=\sum_{\ell\ge0}h_\ell y^\ell$，$h_0=1$。沿 G1740a，第 $2k$ 项产生的余项在总次 $dK+\ell$ 处取到 $h u^{-2k}$ 的 $\ell-k\Delta$ 次。因此令
$$
 \begin{aligned}
 h_\ell={}&-\sum_{\substack{1\le k\le K/2\\ k\Delta\le\ell}}
    \binom K{2k} C_k\big(d(K-2k)+\ell-k\Delta\big)\\[-2pt]
      &\hspace{33mm}\cdot [y^{\ell-k\Delta}](h u^{-2k}),
                               \qquad \ell>0 .
 \end{aligned}                                                  \tag{1745}
$$
右边只含更低次，故唯一确定 $h$，且仍只剩 $(-1)^K y^{an-1}$。用 G1741b 即得形式解。

## G1745b　收敛证明

若 $u$ 收敛，取 $M_k$ 为 $\binom K{2k}|C_k(i)|$ 对 $i\ge0$ 的上界。记 $\|f\|_r=\sum_i |f_i|r^i$。取充分小的 $r>0$，使各 $u^{-j}$ 在 $0\le j\le K$ 时该和有限，且
$$
                \sum_{1\le k\le K/2} M_k r^{k\Delta}
                                \|u^{-2k}\|_r\le1/2 .
$$
由 (1745)，$h$ 的这个和取至任意次数，均不超过一加上该部分和的一半，所以 $\|h\|_r\le2$。每个 $w^j$ 的系数均收敛。按 G1741a，取原函数时每个输入只产生有限个有统一界的乘子，$y$ 次不下降。故 $B$ 收敛，完成 (1743a) 两个方向。
