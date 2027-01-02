# 新域塔确有三倍和循环两段

## G6505a　用一元多项式算三次

记 $L=\mathbb C(X,Y)$，$F=\mathbb C(v,z)$，$K=\mathbb C(U,V)$。因为 $w$ 对 $Y$ 为非退化一次式，$L=\mathbb C(X,w)$。因此 $X,w$ 代数独立，$t,w$ 也代数独立。由 $v=\lambda+w^2-2t$，有
$$
 \mathbb C(t,w)=\mathbb C(v,w),\qquad
                  z=\big(3(v-\lambda)w-w^3\big)/2 .
$$
在系数域 $\mathbb C(v)$ 上这是一元三次多项式，故 $[\mathbb C(t,w):F]=3$。此外 $[L:\mathbb C(t,w)]=a$，为 $X\mapsto\zeta X$、$w$ 固定的循环扩张。

## G6505b　新映射非可逆

得到
$$
                       [L:K]=3a[F:K]>1 .
$$
这是条件构造中非可逆性的独立检验。中间的三次扩张本身不正规。例如 $w$ 对 $z$ 的三次多项式映射在 $w^2=v-\lambda$ 处局部次数二，在该纤维还有一个不分歧点，不能是三次 Galois 覆盖。

将这种三次扩张误作循环扩张会与 G6472 混淆。G6472 只对已经正规的扩张给出群结构。
