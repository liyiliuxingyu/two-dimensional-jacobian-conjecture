# 每个临界点都必须找到同重数的分量

## G6629a　将原线也算在表中

对 $b\in\mathbb C$ 和 $s\ge1$，记
$$
 \mathcal L(b,s)=\{D\subset W^{\rm et}\mid z|_D=b,\
                 \operatorname{ord}_D(z-b)=s\},\qquad
                \nu(b,s)=|\mathcal L(b,s)| .
$$
这里取整条纤维的不可约分量。按 G6625，$\nu(b,1)\ge1$，含原来的 $z=b$。除有限多个 $b$ 外，只有这条线。令
$$
                     r_\alpha=\operatorname{ord}_\alpha
                                        (f(X)-f(\alpha)).
$$

## G6629b　中心的局部次数必须完全相等

若 $R$ 可行，整张新平面到 $W$ 有态射，像在 $W^{\rm et}$ 内，且处处局部同构，理由同 G6611。线 $X=\alpha$ 映到 $z=f(\alpha)$ 的一条分量 $D$，映射有限满。因局部同构，底函数在该线上的阶保持。故
$$
                     D\in\mathcal L(f(\alpha),r_\alpha).
$$
两线间的映射也处处局部同构，故为一次同构。于是必要条件为
$$
       \nu(f(\alpha),r_\alpha)>0
                       \qquad\text{对每个有限临界点}\ \alpha .
$$
仅有重数为 $r_\alpha$ 的倍数不够。多重分量在换底后可能仍然无分歧，却无法充当一条原仿射线。
