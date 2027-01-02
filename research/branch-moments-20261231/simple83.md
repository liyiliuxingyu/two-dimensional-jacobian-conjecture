# 首根多项式给出的充分条件

## G5253a　问题中的两种不可约性

继续取 G5252 的窄区间。记
$$
 \begin{aligned}
   P(W)&=\sum_{i=0}^4\frac{(-1)^i\binom4i}{is-\mu}W^{is-\mu},\\
   H(W)&=W^\mu(P(W)-P(1)),\qquad
                 L(W)=H(W)/(W-1)^5 .
 \end{aligned}
$$
由 [G5064](../ramification-traces-20261230/centercount80.md)，$P(1)\ne0$，$H$ 有且只有一个重根一，重数为五。$L\in\mathbb Q[W]$ 的 $D_*=4s-5$ 个根互异、非零且都不等于一。

采用 [G5124](../outer-cycles-20261230/outergoal81.md) 的几何记号 $\pi^*\Gamma=2\mathcal E+\mathcal D$。下面推导
$$
                L\ \text{在有理数域不可约}\quad\Longrightarrow\quad
                  \mathcal D\ \text{在复数域不可约}.
$$
左端只含两个整数参数。右端假设存在满足 G5248 全部条件的坐标对。推导还要检查分量上各条支的分配。

## G5253b　可取迹的集合

由 [G4986](../shift-relations-20261230/compstatement79.md) 的整性论证，每个几何分量在底 $\mathbb C(b)$ 上都有正次数，纤维中整组的 $w^k$ 之和属于 $\mathbb C[b]$。按 [G5072](../ramification-traces-20261230/fullcount80.md)，除去重复两次的轴解后，还有
$$
         (4s-5)+3+j+t
$$
个普通解。依次来自 $L$ 的单根、中心一的三个近支、有界支及外侧支。这里没有预设同一类支一定落在同一个分量上。
