# 二重分母根的一个系数必须消失

## G6532a　重根标准式

回到 G6528 的纵次数二。按 [G6418](../companion-contacts-20261231/quarticbranch97.md)、[G6424](../companion-contacts-20261231/rationalcubic97.md)、[G6434](../companion-contacts-20261231/cuspsplit97.md)，若三次分支的分母有二重根，移根至零并从因变量扣掉仿射一次部分，换常数后可写
$$
             \mathcal S_c=\{Z^2=1+c z-z^2u\},\qquad c\in\mathbb C .
$$
确实 $D\ne0$ 允许把常数项归一为一。这里 $c$ 非零等价于原 $C$ 非零。坐标替换保持无穷线。由 [G6437](../companion-contacts-20261231/areafactor97.md)，$du\wedge dz/Z$ 是该开集上处处正则无零的二形式，且与 $dU\wedge dV$ 只差非零常数。故它正合，原函数可取常数倍的 $U\,dV$。

## G6532b　用两张平面图展开

写 $H=1+c z/2$，则 $Z^2=H^2-z^2(u+c^2/4)$。取
$$
      W=(Z+H)/2,\quad D_0=-(u+c^2/4)/4,\quad
                          z^2D_0=W(W-H).
$$
按 [G6519](../conjugate-intersections-20261231/generators98.md) 的开图计算，第一图 $W=z^2v$，第二图 $W=H+z^2v'$，交集上
$$
                      v-v'=z^{-2}+(c/2)z^{-1}.
$$
该开图计算仅用 $H(0)\ne0$，不需要预先限制 $H$ 的次数。直接对 $v$ 求偏导得 $u_v=-4Z$，故原二形式为 $-4\,dv\wedge dz$。
