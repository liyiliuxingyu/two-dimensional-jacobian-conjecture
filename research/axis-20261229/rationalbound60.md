# 微分次数上界不需要每个商正则

## G3462a　重新核对有理函数的次数

取 (3456) 的 Laurent 表达，记 $M'= \max_i\deg Z_i$，对非零有理函数取分子总次数减分母总次数，零函数取负无穷。记
$$
             L=M'-\deg J=M-\deg J_* .
$$
清去公因子或同乘单项式不改变这个差。$L>0$ 由 (3461a) 得到。对任何有理函数 $R$，普通坐标偏导使次数至多降低一，由商法则直接成立。因此
$$
   \deg(P\partial_P R),\ \deg(Q\partial_Q R)
                          \le \deg R+p+q-2 .
$$
这里 $\partial_P R=[R,Q]/[P,Q]$，$\partial_Q R=[P,R]/[P,Q]$，分母为非零常数。

最高次面上的解是光滑的。事实上其支撑含共线三点和一个面内而线外的点，该点非零系数阻止仿射关系。由 $L>0$，$W$ 方向对数导数的首系数为零，故可设 $A_*=\sum a_i Z_i$ 次数为 $M'$，否则交换两目标导子。令 $\delta=P\partial_P$，则 $\delta w/w=-A_*/J$，故 $L\le p+q-2=:D$。

## G3462b　只取到第三阶

置 $J_i=\sum k_j^i Z_j$，$J_1=J$。逐项求导有
$$
           \delta J_i=\sum_j a_j k_j^i Z_j-J_{i+1}A_*/J .
$$
所以 $\deg J_{i+1}+L\le\max(M',\deg J_i+D)$。由 $L\le D$ 归纳得 $\deg J_i\le M'+(i-1)D-iL$，与 [G3376](../five-terms-20261229/higher59.md) 的推导相同。整个过程只用了有理次数，没有使用各商在仿射素因子上正则。

在 $\Gamma$ 上至多有四个不同的根次数。固定前两个首系数后，根方向的 Laurent 多项式不恒为零，因为极端项唯一。Vandermonde 矩阵保证存在 $\mu\in\{2,3\}$ 使 $\deg J_\mu=M'$。故
$$
                           3L\le2(p+q-2).                     \tag{3462}
$$
