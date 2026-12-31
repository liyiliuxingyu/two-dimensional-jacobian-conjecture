# 任意无分歧补轴可直接沿底开根

## G6619a　改用长边取根作横截参数

暂离开二次模型。按 [G6501](../conjugate-intersections-20261231/smallgap98.md) 给定矩形型 Keller 对 $P(v,z),Q(v,z)$ 及一条无分歧补轴，设
$$
       t=-\operatorname{ord}v,\qquad
       s=\operatorname{ord}(z-z_0),\qquad 1\le s<t .
$$
在轴一般点取 $T^s=z-z_0$，通过解析单位开根，$T$ 是横截参数。设另一参数为 $\xi$，由 $dv\wedge dz$ 无零极可知 $\partial_\xi v$ 的阶恰为 $1-s$，首系数无零。故 $v$ 在此阶之前全是常数项。又 $v\,dz$ 的横截留数为零，消去 $T^{-s}$ 项。得到
$$
        v=H(T)+T^{1-s}w,\qquad
        H(T)=\sum_{k=s+1}^t e_k T^{-k},\quad e_t\ne0 .
$$
这里 $w$ 正则，$(T,w)$ 为局部坐标。无须假定 $T$ 已在原函数域中。

## G6619b　扩成整张平面

把 $z=z_0+T^s$ 及此式代入 $P,Q$。所得 Laurent 多项式只可能在 $T=0$ 有极，且各负幂系数在 $w$ 的非空开集上全为零。故得到多项式 $\widetilde P,\widetilde Q$。其面积是原行列式乘 $s\,dw\wedge dT$。

此处 $\mathbb C(T,w)=\mathbb C(v,z)(T)$，一般纤维参数 $v$ 独立，$T^s=z-z_0$ 给循环扩张，次数 $s$。因而新平面的目标域次数为旧次数的 $s$ 倍。$s=1$ 时只是 [G6517](../conjugate-intersections-20261231/simplelong98.md) 的换图。$s>1$ 时这是直接的循环构造。
