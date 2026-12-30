# 单独验证缺失的最高系数分支

## G5076a　两个非零有限底点的实例

取 $j=2$，仅要求 [G4787](../adjacent-coefficients-20261230/Wronskian77.md) 的最高系数方程。可取
$$
 \begin{aligned}
 A/w&=1+15w+72w^2+144w^3,\\
 h/w&=1+60w+768w^2+4608w^3+13824w^4+18432w^5.
 \end{aligned}
$$
直接微分得 $3A'h-2Ah'=w$。取 $R_0=32/3$，有
$$
                   h^2-R_0^2A^3=w^2(144w^2+56w+9)/9.
$$
两个非零根确实互异。这里的二次余式也就是 [G4792](../adjacent-coefficients-20261230/shortrem77.md) 的低次多项式乘回原点因子前的形式。未指定满足较低行列式方程的 $D,G,r,k,l$。

## G5076b　其他检验

[evenpoints80.py](evenpoints80.py) 核对上述恒等式、三次单位根上的二阶项、外侧三次式及八组多项式的中心重数。另在 $2\le j\le40$ 的偶数和 $1\le z\le100$ 内，按所列次数限制筛得 1849 组，用两种中心数分别计算导子和极阶。见[输出](evenpoints.log)。这些都是参数等式的检查。

[EvenFibers.lean](EvenFibers.lean) 对次数、总片数、导子一致性、轴外首根的导数和二重根的修正等作局部验证，见[输出](evenfiberslean.log)。未形式化所有分数幂级数的反演及覆盖正规化。
