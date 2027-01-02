# 一条补充行用尽剩余片

## G6125a　同层消去所选行

只看第 $j$ 层的所选行和一条补充行 $i$，假定 $s_i=L_j$。记 $c=d_i/b_j$，补充行的像为 $\Gamma$，其负次首差总和为 G6067 的 $R_\Gamma$。G6123 中
$$
                       Q_{ii}=h_i-1+R_\Gamma .
$$
第一项来自同一高度之自身，其余共轭的正长度按 G6067 各计一次。设
$$
                   T=M/k_j+\sum_{\lambda\text{ 所选且在 }j}
                                       B_{1,\lambda}a_\lambda^2 .
$$
由 G6124，得到不再含 $\Lambda$ 的不等式
$$
        \boxed{\quad R_\Gamma-1+\Delta_i/s_i
                                      \le s_i c^2/T .\quad}
$$
事实上给补充行系数一，所选行系数 $x_\lambda$。除去补充行的对角余项，须最小化
$$
       \sum x_\lambda^2/B_{1,\lambda}
          +k_j\left(c+\sum a_\lambda x_\lambda\right)^2/M .
$$
在 $x_\lambda=-B_{1,\lambda}a_\lambda c/T$ 取到 $c^2/T$，平移后两项的二次部分皆非负。

## G6125b　补充行是浸入时

此时 G6123 还给
$$
              k_j c^2\le(\gamma(s_i)-1)(1-R_\Gamma) .
$$
浸入曲线有至少一个有限多支点。否则正规化同构于其仿射像，参数本身可由两个坐标多项式表示，违反 [G1346](../heights-20261222/basis41.md) 的最小正次数下界 $q>1$。由 [G5389](../translated-contacts-20261231/lowerblocks84.md) 在该点的两个支撑，$2s_i\le M$。故 $\gamma(s_i)\ge1$，上式迫使 $2s_i<M$ 且 $R_\Gamma=0$，即 $c=1$。这个结论不要求补充行也有单轴提升。
