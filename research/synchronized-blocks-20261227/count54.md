# 拼接类数的精确公式

## G2611a　同余映射没有核

记 (2610) 的增量同态为
$$
 \partial:\prod_{i=1}^h\mathbb Z/H_i
          \longrightarrow\prod_{i=1}^{h-1}\mathbb Z/n_{i+1}.
$$
若 $\partial x=0$，在第 $i$ 条边两端，$s_iR'_i x_i$ 与 $R_{i+1}x_{i+1}$ 模 $n_{i+1}$ 相等。两端嵌入都单射，因为 $n_{i+1}=H_i R'_i=H_{i+1}R_{i+1}$ 且 $\gcd(s_i,H_i)=1$。所以所有 $x_i$ 的阶相等，公阶整除全部 $H_i$，只能为一。$h=1$ 时也有 $H_1=1$。

## G2611b　上界与判定

抽象的路径拼接类在选好参考嵌入后为 $\operatorname{coker}\partial$，故数目为
$$
          \boxed{\quad C=
            \frac{\prod_{i<h} n_{i+1}}{\prod_{i\le h}H_i}
            =\frac{\prod_{i<h}R'_i}{H_h}
            =\frac{\prod_{i>1}R_i}{H_1} .\quad}                \tag{2611}
$$
对于实际块，先按同一路径用 G2610 比较两列，再用 G2609。于是同高度与同 $J$ 下自然表示同构类至多 $C$ 种，且给定两列时，同余式有解就是充分必要条件。$h>1$ 时 $n\ge27$，由 G2548 这也恰好判定核的相等。

这里每个实际块都给一个拼接类。未证明每个抽象类都来自某个实际块。
