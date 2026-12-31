# 对任意底次数先把迹移到零

## G6692a　两个底生成的域上的导数

在 G6691 中取 $a\ge2$，令 $E=\mathbb C(T,z)$。在 $J=\mathbb C(T,w)$ 中，$w$ 满足
$$
                  F(W)=z(T,W)-z=0 ,
$$
这里 $z(T,W)$ 表示原来关于 $w$ 的多项式。此式在 $E$ 上不可约，因其对超越元 $z$ 为一次且首系数为单位，故 $[J:E]=a$。将 $E$ 中固定 $z$ 的导数 $\partial_T^\circ$ 延到可分闭包。对每个根 $w_i$ 及对应的 $v_i$，面积恒等式等价于
$$
            \partial_T^\circ v_i=-1/F'(w_i) ,
$$
撇号在此只微分 $W$。这是将 $dw_i\wedge dT$ 写成 $dz\wedge dT/F'(w_i)$ 得到的。

## G6692b　迹只与下层底有关

常数一在 $a$ 个不同根处的 Lagrange 插值多项式仍为一。比较 $W^{a-1}$ 系数，除以 $F$ 的首系数，得 $\sum_i1/F'(w_i)=0$。所以
$$
              g(z)=\frac1a\operatorname{Tr}_{J/E}v
                           \in\mathbb C(z),\qquad u=v-g(z).
$$
这给出唯一使迹为零的底平移。仍有 $I=\mathbb C(z,u)$，$du\wedge dz=dw\wedge dT$，$U,V\in\mathbb C(z)[u]$。此步不要求下层有平面图。次数一时插值比较的是常数项，结论失效，正与 [G6669](../vertical-centers-20261231/linearslope100.md) 相合。
