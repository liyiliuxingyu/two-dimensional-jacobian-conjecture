# 第二次修正满足另一个齐次微分式

## G7556a　比较第一个可能不同的行列式系数

由 [G7554](translateflow111.md) 和 [G7555](canonicalflow111.md)，两行列式之差的 $z^{2r-2}$ 次系数必须为零。其值是
$$
        k A\widehat V'+(k-2)\widehat N D'
               -(r-2)A'\widehat V-rD\widehat N'=0 .
$$
两个差项直接相乘的次数至少低四层，不参与这里的比较。与 [G7546](returnp111.md) 对应的一阶式相比，两个未求导的修正项系数各再减一。

## G7556b　对第 j 层同时推导恢复等式

更一般地，若 $M,U$ 满足
$$
              k A U'+(k-j) M D'-(r-j)A'U-rD M'=0,
$$
置 $L=k+r-j$，$T=k A U-r D M$，则
$$
     T'=L(A'U-D'M),\qquad
     C p\,U=(r/L)T'D-T D',\qquad
     C p\,M=(k/L)T'A-T A' .
$$
后两式要求 $L\ne0$。只直接求导并代入 [G7545](conditions111.md) 的最高式。这里的齐次方程适用于已消去较高层非齐次项后的差，不能自动断言任意一层的原系数都满足它。
