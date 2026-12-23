# 把可能同时消失的矩分层

## G1870a　在一个素位取系数

在 $\mathbb Q(\mu_h)$ 选一个 $P$ 上方的素位，赋值归一化为 $v(P)=1$。横线表示约化。因为 $P>2h$，$h$ 次根约化后仍互异，且 $1,\ldots,2h$ 都是单位。对 $y\in Y$ 定义
$$
   A_y=\sum_{u=1}^{h-1}D_u y^{-Pu}/u,\qquad
   T_{j,y}=\sum_{u=1}^{h-1}(h-u)^j D_u y^{-Pu}\quad(j\ge0).
$$
这些量在所取素位都整。由 $y\notin Z$ 和几何级数，$T_{0,y}=0$。把
$P/(n+P(h-u))$ 作有限几何展开，G1869b 的差给出
$$
    \sum_{y\in Y} c_y y^n
       \left(A_y+\sum_{j=1}^{h-1}
                      \frac{(-1)^jP^{j+1}T_{j,y}}{n^{j+1}}\right)
                       \equiv0\pmod{P^{h+1}}.                \tag{1870}
$$
同余表示差的赋值至少为 $h+1$。不需要假定数域在此素位没有分歧。

## G1870b　用一个多项式约束全部矩

令
$$
    J(t)=\sum_{u=0}^{h-1}\overline D_u t^u
      =(1-t^h)\sum_{z\in Z}\frac{\epsilon_z}{1-\bar z^P t}.
$$
右侧的有理函数和在每个 $\bar z^{-P}$ 有单极点，因此 $J$ 非零。令 $E=t\,d/dt$，则
$$
             \overline T_{j,y}=((h-E)^j J)(\bar y^{-P}).
$$
设 $j_y$ 为 $J$ 在 $\bar y^{-P}$ 的零阶，$1\le j_y\le h-1$。前 $j_y$ 个矩的约化为零，而第 $j_y$ 个非零。因为最高阶导数乘数为 $(-\bar y^{-P})^{j_y}$，且 $j_y!$ 可逆。
