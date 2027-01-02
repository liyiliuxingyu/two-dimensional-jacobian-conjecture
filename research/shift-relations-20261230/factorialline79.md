# 负实根和整数端点

## G4930a　同一多项式的四个自变量

从 G4929 消去首项公因子，定义
$$
 \begin{gathered}
 D(X)=\sum_{j=0}^l \frac{X^j}{\prod_i (b_i+ja_i)!},\\
 T(u)=t\prod_i(k_i C(\delta_i,u))^{a_i}.
 \end{gathered}
$$
则 $D(T(u))=0$ 对 $V$ 的全部四根成立。常数 $t$ 与各 $k_i$ 未知，相除时均会消掉。

对 $a_i\ne0$ 写 $m_i=|a_i|$。若 $a_i>0$，置 $A_i=b_i,\ j_i=j$。若 $a_i<0$，置 $A_i=b_i+la_i,\ j_i=l-j$。于是每个变化的阶乘都为
$$
    (A_i+m_i j_i)!=A_i!\,m_i^{m_i j_i}
                  \prod_{r=1}^{m_i} ((A_i+r)/m_i)_{j_i}.
$$
这里 $(\alpha)_j=\prod_{k=0}^{j-1}(\alpha+k)$。

## G4930b　两个必须取出的因子

向左不能再延长，故某个正坐标有 $A_i<m_i$。该组有一个参数为一，取出对应的 $j!$。向右不能再延长，同样可从负组取出一个 $(l-j)!$。把这两个坐标的平移量记为 $x,y$，各按一次计。

除去正的整体因子和正变量缩放，$D$ 由 $(1+X)^l$ 逐个将第 $j$ 项系数除以剩余的 $(\alpha)_j$ 或 $(\alpha)_{l-j}$ 得到。由 [G4908](../sparse-root-scales-20261230/multiplier78.md)、[G4916](../sparse-root-scales-20261230/risinglean78.md)，其根全为负实数。若 $l=1$ 只有一个根。以下对 $l\ge2$ 再估计它们之间的距离。
