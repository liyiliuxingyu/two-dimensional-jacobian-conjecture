# 首式曲线必须有异参数重合

## G2522a　调用的外部定理

这里单独使用 Arzhantsev 和 Zaidenberg 的 [Acyclic curves and group actions on affine toric surfaces，第 3 页定理 1.1、1.3(a)](https://pure.mpg.de/rest/items/item_3121603_2/component/file_3121604/content#page=3)。前者是 Abhyankar–Moh、Suzuki 的光滑嵌入结论，后者是 Lin–Zaidenberg 的奇异情形分类。两者用于复仿射平面内约化、不可约且单连通的曲线。G2521 的非严格余量无需这一引用。

假定 $(A(z),B(z))$ 在有限参数上单射。该映射是其约化像的有限双有理正规化，作为复空间还是同胚，因为是固有连续双射。像因此单连通。由首式雅可比，有限非零点都浸入。若 $\lambda=1$，则整条像光滑。由上述光滑嵌入结论须 $a\mid b$ 或 $b\mid a$。前者被 $m\nmid b$ 排除，后者需要 $b\mid i$，但 $b\ge m-1>i$。

## G2522b　只在奇点读取参数指数

若 $\lambda>1$，则零点给唯一奇点。由上述奇异情形分类，一个平面多项式自同构把曲线送到参数为 $(t^s,t^h)$ 的曲线，其中 $1<s<h,\ (s,h)=1$。正规化参数的改变是仿射可逆的，且把唯一奇点的参数零送到零。因此
$$
                    \mathbb C[A,B]=\mathbb C[z^s,z^h] .
$$
按非恒定函数减常数后的最小正零阶即得 $s=\lambda$。下一节由截断证明这个环等式也不可能。
