# 循环支轨道的两种验证

## G6649a　任意正整数的证明部分

[AxisSplitting.lean](AxisSplitting.lean) 的四条定理检查 G6637 至 G6640 的数论及权运算。给 $g>0,\ g\mid s$，令 $\delta=(s,r)$，$c=(g,s/\delta)$，$j=g/c$。用约去最大公因数后的互素性证明
$$
                        j\mid\delta,\qquad
                          \delta/j=(\delta,s/g).
$$
另检查新权互素、三种次数关系和 Euler 修正的代数化简。依赖见[记录](axissplittinglean.log)。形式化没有覆盖图的正规化、循环作用来自哪里以及解析根的选取。

## G6649b　有限枚举按实际支标进行

[splitting100.py](splitting100.py) 直接在剩余类上对每个支标加 $s/g$，计算全部轨道与逐支稳定子，并核对其在参数上的作用。对 $s\le50,\ r\le24,\ e\le9$ 内符合条件的 28440 组局部参数逐项检查。再取八种第二局部次数，共 227520 次复合比较。

另对 $f=X^r(1+X)$ 的 40 组截断，用二项式系数直接计算主部，并与对截断原函数微分的结果比较。见[输出](splitting.log)。上述局部参数不保证可由全局 Keller 对实现。
