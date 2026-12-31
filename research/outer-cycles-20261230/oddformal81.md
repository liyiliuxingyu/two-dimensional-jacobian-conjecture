# 用无限下降检查平方恒等式

## G5147a　只用多项式整除

G5144 的最后一步可以不用复分析。设 $K$ 为域，$a\ne0$，若
$$
                        X P^2=(X-a)Q^2
$$
在 $K[X]$ 中成立，代入零得 $X\mid Q$。令 $Q=XQ_1$，消去一个 $X$ 再在零处取值，得到 $X\mid P$。写 $P=XP_1$，再消去公因子，回到
$$
                       X P_1^2=(X-a)Q_1^2 .
$$
若 $P\ne0$，则 $\deg P_1=\deg P-1$，无限下降矛盾。取 $Q(X)=P(a-X)$ 即推出 G5144 的反射式只能在 $P=0$ 时成立。

## G5147b　检查范围

[OddObstruction.lean](OddObstruction.lean) 在任意域上证明上述下降以及反射结论，另证明两个首项和下一项同时相消时系数的必要条件。见[公理记录](oddobstructionlean.log)。没有形式化从 $T_0$ 的分数次幂到反射式的过渡。

[CycleRange.lean](CycleRange.lean) 对 G5125、G5128 及各循环情形中的误差先后关系作整数验证，见[公理记录](cyclerangelean.log)。在大次数的奇数比较中显式保留 $s$ 奇这个前提。只用 $s=4l+d_0$ 与 $4d_0=5j-2$ 不能推出 $s$ 奇。
