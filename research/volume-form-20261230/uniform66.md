# 取消对重根的依赖

## G3941a　比较两种次数

合并 G3939–3940，若 $v>I$，则对每个非零 $F\in\mathbb C[Y]$，
$$
      \left(1-\frac{v-I}{H}\right)D(F)
                    \le\delta(F)\le D(F).
$$
系数至少为 $I/v>0$。若 $v=I$，前已得到精确相等。因而在两种情况下都有
$$
                   I D(F)\le v\delta(F).                     \tag{3941}
$$
任给一般纤维次数上界，商面上满足它的正则函数只占有限维复向量空间。确实由 (3941) 只需保留三个正权变量的有界权单项式。

## G3941b　最低可能的次数

若 $v>I$ 且代回时发生抵消，便有 $r\ge1$ 且
$$
                    \delta(F)\ge r(H-v+I)\ge I .
$$
所以 $\delta(F)<I$ 强制最高项完全不抵消。对 $v=I$ 也成立。在 $D(F)<I\le v$ 的范围，不能有 $V$ 的正幂。此外 $w+w'=Mv$ 且 $M\ge2$，两底中至多一个次数严格小于 $I$。于是
$$
    \{F\in\mathbb C[Y]:\delta(F)<I\}
       \subseteq\mathbb C[W]\quad\text{或}\quad\mathbb C[T] .
$$
这里把零函数的次数定为负无穷，若两底都不小于 $I$，则只有常数。这个陈述只在降次后的商面成立，不能直接施于 $K$，因为 $K$ 未必下降到商面。

[OrderGap.lean](OrderGap.lean) 和[日志](ordergaplean.log)核对九条局部命题，包括竖直阶相消、亏格界所用的整数比较、下标间距及两种次数下界。
