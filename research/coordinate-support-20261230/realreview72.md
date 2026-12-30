# 先回查实参数根的移动

## G4432a　消掉两项导数

独立于前面的曲面图，回查 [G4355](../quartic-support-20261230/countreal71.md)。固定 $C>0,\ 0<x<1$，记 $\langle\ ,\ \rangle$ 为 [G4352](../quartic-support-20261230/discrete71.md) 的格点内积，权为 $(C)_k x^k/k!$。以 $p(y,x)$ 表示其中首一的 $M$ 次正交多项式。取一条实单根 $a(x)$，置 $Q=p/(y-a(x))$。对 $\langle p,Q\rangle=0$ 全求导。因 $Q_x$ 次数至多 $M-1$，$\langle p,Q_x\rangle=0$。再由
$$
          p_x=(y-a)Q_x-a' Q,\qquad yQ=p+aQ ,
$$
得到
$$
                 x a'\langle Q,Q\rangle=\langle p,p\rangle>0 .
$$
权级数和一次导数在任意内闭区间都由多项式乘指数衰减控制。上式没有忽略根随 $x$ 变化产生的项。$M=1$ 时 $Q_x=0$ 亦然。

## G4432b　正根计数

$x\to0$ 和 $x\to1$ 时宜回到未首一化的生成函数，极限分别是 $(-1)^M\binom yM$ 和 $(C)_M/M!$。由多项式系数收敛，前者的单根依次给出各根的左极限，后者在任一有界实区间内最终没有零点。右移的各根恰从 $0,\ldots,M-1$ 走向正无穷。因此固定参数 $y=A-C$ 后，开区间 $(0,1)$ 的根数为
$$
             \min\{ M,\ \max(0,\lceil A-C\rceil)\}.
$$
此处没有得到非实方向上的分离。下一段用有理数的素因子。
