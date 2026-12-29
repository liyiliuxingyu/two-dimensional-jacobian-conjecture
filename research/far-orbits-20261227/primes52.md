# 在分圆域上选一个不坏的素数

## G2357a　只需初等的素数乘积界

记 $\vartheta(n)=\sum_{\ell\le n,\ \ell\ {\rm prime}}\log_2\ell$。有 $\vartheta(n)\le3n$，且对充分大的 $n$ 有 $\vartheta(n)\ge n/2$。上界由
$$
        \vartheta(n)-\vartheta(\lceil n/2\rceil)
                   \le\log_2\binom n{\lfloor n/2\rfloor}\le n
$$
归纳，$n=1,2$ 直接检查。下界取偶数 $N=2\lfloor n/2\rfloor$，中间二项式至少为 $2^N/(N+1)$。其中每一素数的指数至多为 $\lfloor\log_\ell N\rfloor$，因阶乘赋值每层的取整差至多一。因此
$$
       \vartheta(n)\ge N-\log_2(N+1)-\sqrt N\log_2 N .
$$
末项估计所有不超过 $\sqrt N$ 的素数的额外贡献。

## G2357b　避开分母与分圆分歧

令 $d_*=[E(c):E]$。存在素数 $\ell$ 满足
$$
        \ell>4d_*,\qquad \ell\nmid mB,\qquad
        \ell=O(d_*+\log r).                                  \tag{2357}
$$
取 $n$ 为 $32d_*+4(1+\log_2(mB))$ 的上取整再加上 G2357a 的一个固定阈值。则 $\vartheta(n)-\vartheta(4d_*)>\log_2(mB)$，故区间内的素数不可能全都整除 $mB$。又 $B\le r^L,\ m\le r^{A_0}$，给出上界。这里以及后面的常数允许依赖 $A_0$ 和 G2351 固定的四个整数。
