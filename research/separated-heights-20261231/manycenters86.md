# 回到偶次模型的多中心问题

## G5556a　保留真实模型的方程

沿 [G5248](../branch-moments-20261231/slopes83.md) 取 $V=G-2DX+AX^2,\ B=D/A$。$h$ 是 $U$ 的三次首系数，$3A'h-2Ah'=w$。记 $A\sim\Delta^2w^{2j},\ B\sim\beta w^z$。此处只取
$$
   z\ge1,\quad j\ge z+2,\quad s=j+z,\quad \mu=5j-2,
               \quad n=4s-\mu,\quad g=\gcd(s,n).
$$
由 [G5061](../ramification-traces-20261230/evensetup80.md)，$j$ 为正偶数，$n=4z+2-j\ge2$ 且 $n\ne s$。故 $4\le j\le4z,\ 2\le n\le3z<2s,\ \mu>2s$。不使用 $g=1$ 或 $3j\le8z$。

## G5556b　待排除的取法

取 [G5072](../ramification-traces-20261230/fullcount80.md) 的普通部分中非空的一组完整分量。考虑以下两个条件。

* 不含任何外侧支，即没有 $w$ 比 $T$ 增长更快的支。
* 在每个 $\omega^g=1,\ \omega\ne1$ 处，五条同尺度支或全取或全舍，允许不同中心独立作选择。

这里 $T=(V^\circ/a)^{1/(2s)}\sim w_0,\ a=\Delta^2\beta^2,\ w_0=b^2-cb^4$。第二条不限制中心一的三条普通近支，不限制单根与有界支。以下要证明没有这样的组。这将隔离单中心证明中对根簇完整性的需要。
