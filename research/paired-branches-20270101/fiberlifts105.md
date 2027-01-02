# 先从一般纤维恢复整个圆盘

## G7044a　给每个极点规定整数上界

固定一般的复数 $f$，令 $C_F$ 是 $F=f$ 的光滑完备模型。按 [G6913](../simple-directions-20270101/genusnecessary103.md)，$x$ 次数为 $uB$。记 $D_G$ 为 $G$ 在 $C_F$ 上的极除子，取整数 $0\le k\le u$，置
$$
                  D_k=\left\lfloor\frac{k}{v}D_G\right\rfloor .
$$
取整逐点作。任意 $H\in L(C_F,D_k)$ 都有唯一表达 $P(x,y)$，关于 $y$ 的次数小于 $uB$，系数在 $\mathbb C(x)$。在一般纤维的仿射部分 $H$ 正则，故有多项式代表。除以 $F-f$ 可知正规余式的系数只可能在 $a(x)$ 的根处有有限极点。

在任一特殊底值按 G7032 取全部 $uB$ 个根，记为 $y_\alpha$。同组不同根之差恰有极阶 $\rho_i$，来自剩余根简单且不同。相应的 $P(x,y_\alpha)$ 有极阶至多 $kE_i$。反向，这些分数界在各点乘以局部次数并利用整数阶即给原来的逐点取整。

## G7044b　根值插值

依普通 Lagrange 公式，
$$
             P(x,y)=\sum_\alpha P(x,y_\alpha)
                \frac{F(x,y)-f}{F_y(x,y_\alpha)(y-y_\alpha)} .
$$
在组 $j$ 的根上 $\nu(F_y)=uE_j-\rho_j$。故来自组 $j$ 的一项在组 $i$ 的自由变量上最高指数不超过
$$
          uE_i+(k-u)E_j+\rho_j-d_{ij},
                             \qquad d_{ii}:=\rho_i .
$$
同组恰给所需上界。下一章核对异组的符号，这里尚未约束恢复后的实际纵次。
