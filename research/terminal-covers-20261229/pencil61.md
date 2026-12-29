# 有理函数复合的两值判据

## G3508a　输入只用目标函数

此后重新取任意复平面 Keller 对 $P,Q$，写
$$
                K=\mathbb C(P,Q)\subset L=\mathbb C(x,y).
$$
在目标变量 $s,z$ 中取非常数 $T=F/G$，$F,G\in\mathbb C[s,z]$ 互素。假定

1. 对每个 $c\in\mathbb C^*$，$F-cG$ 没有重因子。
2. $F,G$ 代数无关，或其中一个是常数。

则对任意非常数 $v\in L$ 和 $R\in\mathbb C(t)$，若 $R(v)=T(P,Q)$，则 $v\in K$。更精确地，若 $n=\deg R>1$，则适当分式线性换元后有
$$
                          v_1^n=T(P,Q).                      \tag{3508}
$$
这把 [G3203](../contracted-lines-20261229/twobranchtargets58.md)–[G3204](../contracted-lines-20261229/nonnegativetheorem58.md) 的复合论证与三项支撑分开。第一条允许某个组合是非零常数。

## G3508b　为何拉回保留重数

每个目标不可约多项式拉回后仍非常数，由 $P,Q$ 代数无关。沿其任一不可约分量，像不可能缩到一点，因为微分可逆。故该像在目标曲线中稠密，在光滑一般点拉回局部参数仍为局部参数。即每个分量重数一。不同目标素因子的拉回也互素，因它们的交集有限。

于是任意 $u\in L^*$ 若有 $u^n\in K$，则 $u\in K$。分解目标有理函数的分子分母，每个素因子的指数均须被 $n$ 整除，复常数可开根，再比较两个根即可。这一步与 [G3202](../contracted-lines-20261229/pencilreduction58.md) 相同。
