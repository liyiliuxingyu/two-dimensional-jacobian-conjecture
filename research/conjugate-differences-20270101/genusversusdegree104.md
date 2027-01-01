# 同一不等式的两种精度

## G6962a　不能把取整移到括号里面

当 $B\le K+1$，[G6922](../simple-directions-20270101/shortplus103.md) 仍给较精确的 $d_F\le\lfloor m/v\rfloor$，从而 [G6915](../simple-directions-20270101/combined103.md) 中的首式可用。仅有 G6961 时，$\lfloor(n-1)m/v\rfloor$ 可能严格大于 $(n-1)\lfloor m/v\rfloor$。例如 $n=10,\ m/v=5/2$，两者分别为二十二和十八。这个数例只比较取整。

所以在 $K+1<B\le2K$，得到了同样的未取整亏格界，但没有证明相同的辅助函数次数界。对次数仍可用 G6953 或直接逐组计算。

## G6962b　两种次序只在放松后合并

设 $l=\min(p,q),\ h=\max(p,q)$，令
$$
           H_0=\max\{A-2B,\lceil(A-B)/2\rceil\}.
$$
由 [G6914](../simple-directions-20270101/floorheight103.md) 及 $a_F\le m$，在 G6961 的整个范围内有
$$
               m\ge\frac{pq(H_0+2B)}{2(lB+h-1)}
                 \ge \frac{pq A}{2(lB+h-1)} .
$$
若有外端资料，仍应先对两个次序分别用 G6961b。代入 [G250](../rulings-20261219/cost18.md) 的整数上界得到 [G6917](../simple-directions-20270101/uppercomparison103.md) 的消元条件，现在适用范围扩大到 $B\le2K$。这个必要条件本身尚不能排尽所有候选。
