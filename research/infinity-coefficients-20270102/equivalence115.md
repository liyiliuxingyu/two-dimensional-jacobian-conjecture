# 两个换元函数的闭式

## G7818a　表达为一个根的整数幂

把 [G7816](rationalq115.md) 和 [G7817](endpoint115.md) 代回 [G7814](unitform115.md)。有 $W=(1-s)^{N/3}B^N$，于是
$$
             \sigma=\frac{s}{1-s}B^{-3},\qquad
             h=(1-s)^k B^m .
$$
直接相乘，$h^3\sigma^m=s^m(1-s)$。由 $3d=N-1$ 与 $kN-dm=m-1$ 又得
$$
          \sigma^N=\frac{s^N}{(1-s)H^3},\qquad
          h^N=(1-s)^{m-1}H^m .
$$
这些化简中 $(1-s)$ 的次数不能按 $s$ 处的单位略去，否则无法判断有理性。

## G7818b　再验一次行列式

在 $r$ 坐标下 $\sigma=rQ^{-3/N}$。由 [G7816](rationalq115.md)，
$$
 \frac{d\sigma}{dr}
        = Q^{-3/N-1}(Q-3rQ'/N)
        =Q^{-3/N-1}(1+r)^d .
$$
乘以 $dr/ds=(1+r)^2$ 以及 $h^2=(1+r)^{-2k}Q^{2m/N}$，两组指数都归零，得到 $h^2\sigma'=1$。这项验证不经过 [G7814](unitform115.md) 的线性化，能检查分数幂和坐标方向。
