# 用迹分裂核对每一层的开集

## G6664a　有限像的仿射性

G6663 给有限满射 $f:S_0\to X_I$。$X_I$ 光滑正规，特征零下把域迹除以域次数，给
$$
                     f_*\mathcal O_{S_0}\longrightarrow\mathcal O_{X_I}
$$
且在包含的结构层上是恒等。因为整元素的迹仍整，落在正规底的局部环。对任一拟凝聚层 $\mathcal M$ 张量这个分裂，有限态射的投影公式给 $\mathcal M$ 为 $f_* f^*\mathcal M$ 的直和项。故
$$
               H^1(X_I,\mathcal M)
                       \ \text{是}\ H^1(S_0,f^*\mathcal M)=0
                                      \ \text{的直和项}.
$$
$X_I$ 拟紧，由 [Serre 仿射性判据](https://stacks.math.columbia.edu/tag/01XF) 得仿射。此证明没有假定 $f$ 无分歧。

## G6664b　比较开集之间的映射

若 $I\subseteq J\subseteq L$，$W_J\to W_I$ 在 $X_J$ 上的像包含于 $X_I$，且限制局部同构。证明同 G6663 的解析截面论证。这里不保证限制是有限满射。

$X_I$ 由原平面支配，$dU\wedge dV$ 正合且处处无零。因此可以使用 [G241](../rulings-20261219/ruling18.md) 的仿射底纤维化。与 [G343](../contact-20261220/base20.md) 用于比较某一次上层的开集不同，$X_I$ 的定义不涉及原平面内哪条曲线被选作提升。
