# 取总和不被大素数整除的差

## G1933a　有限傅里叶变换

写 $\mu_D=\mu_h\mu_P$，记两个子集为 $E_\pm$，$y\in\mu_h,\ z\in\mu_P$。周期条件使
$$
    d(y)=\mathbf1_{E_+}(yz)-\mathbf1_{E_-}(yz)
$$
不依赖于 $z$，且 $d$ 非零、和为零。令 $b_z(y)=\mathbf1_{E_+}(yz)$。在 $d(y)\ne0$ 处所有切片 $b_z(y)$ 相同。因 $\sum_{z,y} b_z(y)=m$ 不被 $P$ 整除，不能所有切片的总和模 $P$ 相同。故可固定 $z,z'$ 使
$$
         c(y)=b_z(y)-b_{z'}(y),\qquad
                        P\nmid \sum_y c(y).
$$
这样 $c,d$ 均取值于 $\{0,1,-1\}$，支集不交。

写 $\widehat f(j)=\sum_{y\in\mu_h} f(y)y^j$，记 $C_j=\widehat c(j)$，$D_u=\widehat d(Pu)$。特别 $P\nmid C_0$。这里 $C$ 表示傅里叶系数，与几何参数无关。

## G1933b　本原频率必须出现

只要 $\gcd(u,h)=1$ 就有 $D_u\ne0$。否则由分圆自同构，全部本原频率为零，$d$ 将是一个模 $p$ 的函数和一个模 $q$ 的函数之和。由 [G1912b](../terminal-pairs-20261223/periods47.md) 使用整数跨度及零均值，至多有一个非常数项，与最小周期 $pq$ 冲突。
