# 实际参数的长度不足以容纳第二个零点

## G4125a　相反的严格不等式

若 $h\ge2$，则 $D_*=\tfrac12+h/3<h$。于是
$$
       L-1=M-r\ge a(h-1)\ge ah/2,\qquad
        rD_*<ah<\min(A_L,4u_{L-1}).
$$
这也验证了 G4123 所需的 $D_*<A_L$。因此 $r^2D_*^2<4u_{L-1}A_L$，违反 G4124。

若 $h=1$，由 $k=(2a+1)\ell-2\mid2a+2$ 和 $a\ge2$ 知 $\ell=1$ 且 $2a-1\mid3$，只能 $a=2$。故 $M=3,r=2,L=2$，此时 $rD_*=5/3<A_L,4u_{L-1}$，同样矛盾。整数 $r$ 若为一，G4121 的相邻项判据已足够。

## G4125b　验证覆盖范围

[ShortInterval.lean](ShortInterval.lean) 的八条局部命题检验平均值消元、对角项下界的无分母形式、相邻乘积估计、两端拼合以及总不等式等步骤，见[记录](shortintervallean.log)。递推到区间求和仍需手证。

[homogeneous68.py](homogeneous68.py) 除 G4117 的符号运算外，又精确抽查四百六十八组系数转写和递推、一万二千六百一十六组长度条件，见[记录](homogeneous.log)。一般结论使用 G4121 至本章的不等式证明。
