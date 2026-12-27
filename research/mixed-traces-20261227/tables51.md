# 混合分量与纯远分量的两张矩表

## G2236a　全部可用最高项

令 $j_a=ra+\lceil a/m\rceil$，$a\ge1$。按 G2235，在混合分量上若 $H_0=h$，则
$$
         j\sum_{i\in F}\kappa_i^a c_i^j=\text{常数}
                       \quad(j_a\le j\le B).
$$
常数可随 $a$ 与分量变化。即使 $j_a=B$，该区间的单项结论仍有意义但不增加限制。对纯远分量，即使 $H_0<h$，由 G2224 直接得
$$
          \sum_{i\in F}\kappa_i^a c_i^j=0
                       \qquad(j_a\le j\le\lfloor h/N\rfloor).
$$
$a=0$ 时在第二式取 $j\ge1$，第一式则改用 G2220 的未乘 $j$ 的常数。

## G2236b　全体标号给独立核对

对整个有限曲面映射 $F$，任一权 $j<\min(p,q)$ 的正则函数，其域迹为常数。证明只需在一般方向 $(X,Y)=(s^p x,s^q y)$ 考察。首式方程
$$
          c^p A(\kappa)=x,\qquad c^q B(\kappa)=y
$$
有 $M$ 个不同的解，其中 $\kappa c\ne0$，由 (317b) 与 G325b 的同一消元，避开零处的特殊比值即可。沿这些解 $w=O(s), L=O(s^r)$。故多项式迹在一般方向为 $O(s^j)$，对 $X,Y$ 权 $p,q$ 的次数至多 $j$，只能是常数。

在临界像参数上计入 $e=n+1$ 重的已知解以及全部普通解。迹可如此特殊化，因为有限光滑等维曲面之间的态射平坦，或在一般临界像点以局部自由基取乘法矩阵的迹。记全部远标号集为 $F_{\rm all}$，比较 $w_*^j$ 的系数，得
$$
    \sum_{i\in F_{\rm all}} c_i^j=-K,\quad
    \sum_{i\in F_{\rm all}}\kappa_i^a c_i^j=0
                       \quad(1\le j<\min(p,q),\ 1\le a\le mj/(mr+1)).
$$
第一式只用 $w^j$，$K=e+n(N-1)$。第二式使用 G2235 的实现，全部近支在该权不贡献。
