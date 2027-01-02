# 在三个坐标图中实现相同的伸缩

## G7663a　先把常数化为一

用 [G7448](../mixed-primitives-20270102/singlechart110.md) 的 $c\ne0$，把旧 $s$ 换成新 $s$ 的 $c$ 倍，相应以 $cz_{\rm old}$、$q_{\rm old}/c^3$、$P_{\rm old}/c^9$ 为新坐标。由 [G7450](../mixed-primitives-20270102/xdegrees110.md)，把两个目标分别除以 $c^{99},c^{63}$，则最高横次系数成为
$$
                  s^{88}(s-1)^{11},\qquad s^{56}(s-1)^7 .
$$
由 [G7454](../mixed-primitives-20270102/uniqueinvert110.md)、[G7469](../mixed-primitives-20270102/cubicpoly110.md)，图间关系可写为
$$
        X=z^3q+bz^2-1,\quad z=1/s,\qquad
              P=(1-z)q^3-dq^2+Bq,\quad t=1/q.
$$
这里 $b,d,B$ 记变换后的系数。仍有 $d\ne0$，但以下推导不需要这点。

## G7663b　公共伸缩要取几次根

将 [G7649](smallprime113.md) 及 [G7654](gonedegree113.md) 的两次伸缩合成一次，乘在首式根上的是 $\tau\ne0$。对压缩前的变量 $p$，取 $\alpha^4=\tau$，令新 $p$ 等于旧 $p$ 乘 $\alpha$。因底域为复数，必有这样的 $\alpha$。不要求 $\alpha$ 在 $V$ 中为单位。
