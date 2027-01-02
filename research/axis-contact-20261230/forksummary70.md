# 行列式极点在含一次因子的临界点上

## G4258a　两种可能的重数

在 $V=YX^2+Y^r,\ s=r-1\ge2$ 时由 G4249–4257，有 $Y$ 为轴参数。若 $b_R>0$，只可能有
$$
 \begin{array}{c|c|c|c|c}
     m&\text{位置}&k& b_R&\mu_U\\ \hline
     2&s=2\nu,\ c^2=r &r&\nu+1&0\\
     3&2\nu>s\ \text{或}\ 2\nu=s &r&1&r-2
 \end{array}
$$
第二行的等权方向还要满足 G4257b，高接触时 $\nu\ge s$。其余已存在的局部解在该点均无极点。特别 $m\ge4$ 时，该点的全部 $\mu_V=r+1$ 都进入 [G4201](../mixed-cubic-20261230/globalpole69.md) 的共同临界余项。

## G4258b　覆盖的计算

[fork70.py](fork70.py) 直接消元 $2000$ 对权次矩阵，分别检查 $20073$ 个偶次与同样多个奇次的单项式。还核对 $310$ 个等权系数表和 G4253b 的不相容例子，见[记录](fork.log)。[ForkOrders.lean](ForkOrders.lean) 核对十二条局部命题，包括两项整除、极点分类用的不等式和三次方向关系，见[报告](forkorderslean.log)。

这些临界点在 [G4192](../mixed-cubic-20261230/finalchart69.md) 中只来自 $\beta=0,\ W=Q=0,\ C'(0)=0$。若 $r=2$ 则应使用 G4247 的表。下一步直接在未改变的 $W,Q$ 上检查奇次约束。
