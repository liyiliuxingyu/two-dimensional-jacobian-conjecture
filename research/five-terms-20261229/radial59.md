# 负向面的共同方向和本原关系

## G3335a　方向与首系数

令 $p=\deg P=gd,\ q=\deg Q=ge,\ \gcd(d,e)=1$。作一般线性源坐标变换，使关于 $y$ 的次数达到总次数，最高 $y$ 次项系数为 $A_0,B_0$。据 [Nguyen Van Chau，2004，定理 1](https://www.impan.pl/shop/en/publication/transaction/download/product/85283#page=2)，$A_{P,Q}$ 每个不可约分量都有多项式参数式，其两坐标首项分别为 $A_0\xi^{md}$ 与 $B_0\xi^{me}$，其中 $m>0$ 可随分量变化。另见 [G3310](../contracted-lines-20261229/trueinertia58.md)。所以沿 G3334 的弧，若 $r,t$ 至少一个为负，则
$$
        (r,t)=-\rho(d,e),\quad\rho>0,\qquad
        s^e z^{-d}\longrightarrow\kappa=A_0^e/B_0^d .
                                                               \tag{3335}
$$
称这种面为负向面。其余面的法向量前两坐标均非负。负向面至少有一个，否则沿第一坐标正方向任意平移 $\Delta$ 内一点都仍在所有面限定的半空间内，违背有界性。

## G3335b　格而非饱和格

负向面上，(3334) 的所有提升均满足 $S^e T^{-d}=\kappa$。两提升之比遍历两个差向量 $u_j-u_i,u_h-u_i$ 所定义的环面同态之核，包括其有限部分。特征 $(e,-d,0)$ 在核上恒为一，故
$$
          (e,-d,0)\in\mathbb Z(u_j-u_i)+\mathbb Z(u_h-u_i).
                                                              \tag{3335a}
$$
确实，经 Smith 标准形，核由两个单位根群和一个自由乘法群构成，相应的两个指数必须各被对应对角元整除，第三个指数必须为零。

按 $k_i<k_j<k_h$ 排序。写 $k_j-k_i=\delta u,\ k_h-k_j=\delta v$，其中 $u,v$ 互素。差格内第三坐标为零的子群由 $v u_i-(u+v)u_j+u u_h$ 生成。因 $(e,-d,0)$ 本原，该生成元只能是
$$
                    v u_i-(u+v)u_j+u u_h=\pm(e,-d,0).        \tag{3335b}
$$
