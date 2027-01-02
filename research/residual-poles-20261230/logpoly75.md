# 不用部分分式的证明

## G4653a　对数导数的分母

令 $H=tU$。若 $P\mid H^N$，则 $P\mid HP'$。可按 $N$ 归纳，将 $P=P_1 P_2$ 分解为 $P_1\mid H^{N-1}$ 与 $P_2\mid H$，再用乘积求导。故存在 $L,M$ 满足
$$
                HP'=PL,\qquad HD'=DM,\qquad
                M=dU+(d+1)t U' .
$$
比较次数得 $\deg L,\deg M<\deg H$，零多项式也容许。此处 $d$ 为 G4652 的正整数。

## G4653b　把二重接触降为一重

对 $V^2\mid P-D$ 求导得 $V\mid P'-D'$，从而
$$
                   V\mid PL-DM,\qquad V\mid D(L-M).
$$
由互素与次数上界 $L=M$。但 $P(0)\ne0$ 给 $L(0)=0$，而 $M(0)=dU(0)\ne0$。此证法在任意特征零域上只需 G4652b 的多项式输入。

[LogCount.lean](LogCount.lean) 的八条形式命题完成这一段，见[公理报告](logcountlean.log)。程序把 $d$ 写为自然数加一。证明整除的归纳只用整环的乘积分解和形式导数，没有在代码中添加关于零点重数的公理。
