# 轴参数次数由两行限制

## G7832a　先给一般上界

置 $L=\mathbb C(f,g)$。由 [G7829](polynomialfield115.md) 可取共同多项式参数 $\theta$，次数等于 $e=[\mathbb C(s):L]$。将 [G7831](ramifier115.md) 应用于它，得到
$$
              e\le1+\deg J_1 .
$$
此外 $e$ 整除每个非常值轴函数的次数。若 $J_1$ 是非零常数，则 $e=1$，于是
$$
                 \mathbb C(f,g)=\mathbb C(s).
$$
这一步使用的是特征零的 $\deg\theta'=\deg\theta-1$。不能把它用于导数恒零的不可分参数。

## G7832b　本原和逐点单射的区别

轴像为曲线时，函数域相等只保证参数对一般点唯一。在少数像点仍可有多个不同参数，单个参数也可在像支上有零导数。由 [G7829](polynomialfield115.md) 的首一方程，$s$ 对轴像的坐标环整。因 $\mathbb C[s]$ 整闭，参数直线即该曲线的正规化。

所以退化和自交仍要在正规化上分别研究。[G5027](../ramification-traces-20261230/tangentpair80.md)、[G5028](../ramification-traces-20261230/matchingtangent80.md) 所用的不同参数间的交数没有被这一结论排除。
