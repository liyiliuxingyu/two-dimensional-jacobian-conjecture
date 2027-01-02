# 符号重算和形式化覆盖到哪里

## G6525a　用有理测试对重算积分

在 [transfer98.py](transfer98.py) 另取 $P=v^m z^n,\ Q=Jv^{1-m}z^{1-n}/(m-n)$，故 $PQ=Jvz/(m-n)$。它在环面满足行列式方程。代入 G6509 并取首根系数一时，利用留数换元和分部积分，
$$
 [Y_0^j]\,(P Q)=\frac1j[w^{-1}]
                   \left(\partial_w(PQ)\,P^{-j/N}\right),\qquad j>0 .
$$
这是形式 Laurent 系数恒等式。[输出](transfer.log) 独立核验了 G6515 的三项，并检查 66 组截断后的局部行列式。初算时未合并的符号幂改写为 $X/t^2=X^{2a+1}$。该有理对含负次幂，不能作为多项式反例。

## G6525b　两张图与两个形式文件

[twocharts98.py](twocharts98.py) 对不定函数验证图变换及括号，再用多项式系数运算替换逐项展开。[结果](twocharts.log) 另有 13 次主部检查、221 项首系数检查。

[CuspTransfer.lean](CuspTransfer.lean) 和 [TwoCharts.lean](TwoCharts.lean) 各有八条局部命题，覆盖有理数运算、三次方程、图间关系及整数阶差。[第一份记录](cusptransferlean.log)和[第二份记录](twochartslean.log)列出各条公理依赖。正规化、解析坐标及 Laurent 系列推导仍属手证。
