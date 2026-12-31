# 最大无分歧开集为平面时禁止换片

## G6714a　域自同构给出正则变换

设 $X_J$ 同构于平面，$[J:K]>1$。任何 $\sigma\in\operatorname{Aut}_K J$ 都置换整闭包 $W_J$，并保持 $X_J$。在这张平面上取矩形坐标 $T,w$，由 [G350](../orbits-20261220/rigid21.md)，$\sigma$ 作用在内在底上为一次变换。因保持 $dw\wedge dT$，必有
$$
                  (T,w)\longmapsto
                     (\alpha T+\beta,\alpha^{-1}w+P(T)),
                  \quad P\in\mathbb C[T].
$$
此变换有有限阶，因为 $J/K$ 有限。若 $\alpha=1$，先在底上再在纤维上使用特征零，得 $\beta=0,\ P=0$。

## G6714b　非平凡时一定有固定点

若 $\alpha\ne1$，底变换有唯一固定点，在该纤维上的仿射变换斜率为 $\alpha^{-1}\ne1$，也有唯一固定点。局部同构的换片有固定点就于某邻域恒等，故全域恒等，矛盾。于是
$$
                X_J\simeq\mathbb A^2\quad\Longrightarrow\quad
                     \operatorname{Aut}_K J=1 .
$$
这里使用的是整个无分歧开集为平面。只知其中有一张平面图时，换片可能把它移到另一张图。
