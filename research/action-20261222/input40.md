# 从一般水平投影重新出发

## G1254a　两个投影不要混同

设 $F=(P,Q)$ 是复平面多项式映射，雅可比为常数 $K\ne0$。依 [G247](../rulings-20261219/rectangle18.md) 归约后设
$$
    \operatorname{Supp}P\subset[0,a]\times[0,b],\qquad
                  [x^a]P=y^b,\quad a>b>0 .
$$
保留 [G1233](../critical-20261221/residue39.md) 的严格支撑条件。置 $A(x)=[y^b]P$，所以 $\deg A=a$。取任意一个 $F(X,Y)=F(R,S)$ 的非对角不可约分量 $Z$。记
$$
       n=[\mathbb C(Z):\mathbb C(Y,S)],\qquad
             d_Z=[\mathbb C(Z):\mathbb C(X,Y)] .
$$
由 [G1231](../critical-20261221/horizontal39.md) 两者均有限。第一数取两点的高度为底，第二数固定其中一个点。$d_Z=1$ 对应有理自对应，$n=1$ 已排除。

## G1254b　势函数

由 [G1246](../critical-20261221/potential39.md)，取 $W$ 满足
$$
    dW=X\,dY-R\,dS,\qquad
    W^n+\sum_{i=1}^n C_i(Y,S)W^{n-i}=0,\quad\deg C_i\le i .
                                                               \tag{1254}
$$
方程首一既约。有限高度平面的素除子上，横坐标只允许在 $Y=0,S=0$ 和 [G1244](../critical-20261221/top39.md) 的非恒等射线上有极。轴上只有对应的一侧允许有极，极阶小于一。射线上两边极阶均至多二分之一。极阶以底除子的局部参数为单位，根按共轭逐个计数。
