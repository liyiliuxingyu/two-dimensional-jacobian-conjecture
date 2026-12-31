# 两套底参数下同一条低重轴

## G5507a　两个极阶之差

在 G5506 中若每部分只有一个临界值，则用 G5502 得一条补轴。写 $D=fd$，仍取该处 $G,n,t,E$。现在真实的两阶数为
$$
 \begin{gathered}
    r=\operatorname{ord}(X-c)=nG,\qquad
    s=-\operatorname{ord}Y=r-a=G,\\
    A_c=GD,\quad B-A_c=ED,\quad
    B=(G+E)D,\quad B_c=tD,\quad E=(n-1)G+t .
 \end{gathered}
$$
特别正整数 $G$ 整除 $r$，$r>s$，且 $(G,E)=1$。若改回 [G464](../widths-20261220/finite25.md) 的 $1/Y$ 底，补轴单独成组且只有一个末中心。这与 G5499 的结论一致。

## G5507b　在何时可直接套用

例如该低重根的补轴像都为同一 $\Gamma$，倍数恰等于 [G471](../widths-20261220/center25.md) 的 $b=B/h$。原线和所有这些轴的正幂截断轨道相同，给定前缀后 $\Gamma$ 的实际高度唯一。故 G5505a 适用，且
$$
                h=(G+E)f,\qquad A_c/b=G f,\qquad B_c/b=tf .
$$
这推出 $h\ge3$，取等时 $G=f=t=1,\ n=2,\ E=2$。这次从混合组的两个极阶独立恢复了 [G2132](../boundary-orders-20261226/three50.md) 的最小参数表，尚未说明该表能由全局矩形实现。
