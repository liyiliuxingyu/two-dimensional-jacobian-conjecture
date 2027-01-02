# 把矩阵非消失的返回步骤形式化

## G7541a　不要求系数环本身是域

设 $R,L$ 为交换环，$K$ 为域，$\sigma:R\to L$ 为环同态，$\iota:R\to K$ 为单射环同态。若 $M$ 是 $R$ 上有限方阵且 $\det(\sigma M)\ne0$，则
$$
                  \det(\iota M)\ne0 .
$$
否则由行列式与同态交换，$\iota(\det M)=0$，单射性给 $\det M=0$，再作 $\sigma$ 就与非零假设冲突。这里 $L$ 无需嵌入 $K$。

取 $R=\mathcal O$ 可处理 [G7534](firstsolve111.md)，取 $R=\mathcal O[1/\det\mathcal A]$ 可处理 [G7538](minors111.md)。后一环的同态存在依赖前一个非零子式，不能把顺序颠倒。

## G7541b　从列消去回到矛盾

[Lean 文件](LiftedMinors.lean) 的 $\mathrm{detLift}$ 证明上节的一般命题。$\mathrm{firstUnique}$ 证明在非零行列式下线性系统的解至多一个，$\mathrm{columnObstruction}$ 排除核中带有一个坐标一的列。$\mathrm{reductionObstruction}$ 将非消失返回和后一矛盾连接。

一般定理只要求 $\iota$ 单射，不需要把 $\sigma$ 扩充到整个复数域。$\mathbb Q(\xi)$ 上的所有元素也不可能同时按模十九取值，必须保留对分母的限制。
