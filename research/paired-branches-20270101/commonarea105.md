# 大中心简单轨道的排除及适用范围

## G7017a　两种最高权穷尽

设满足 [G6997](../conjugate-differences-20270101/firstfour104.md) 的等号条件，且在一个中心值极点的分离面上有 $J=e+4$ 和唯一一条简单非零轨道。由 [G6997](../conjugate-differences-20270101/firstfour104.md) 得 $e\equiv1\bmod3$，故 $e\ge7$。于是 [G7002](../conjugate-differences-20270101/uniquefour104.md)、[G7003](../conjugate-differences-20270101/firstbreakfour104.md) 给 G7008 的输入。由 G7010，修正多项式次数至多 $c$。G7014 排除严格不等，G7011、G7015 和 G7016 排除相等。故这种首面不可能。

这一论证和 [G6889](../simple-directions-20270101/tiedremainder103.md) 的共同点是余式只需在第二目标多取一阶。此处换底阶三、修正项次数和原面积指数均重新计算。不能把前卷二十一阶的数值结论直接代过来。

## G7017b　抽取一个通用障碍

更一般地，若 $P,R$ 是 $w,s$ 的多项式，且对 $T=s^2+As+C$ 有
$$
   P=d+f(s+A)\bmod T,\quad R=gT\bmod T^2
$$
其中 $d$ 为常数，$A,C,f,g$ 均为 $w$ 的多项式，则 $P(w,z^e),zR(w,z^e)$ 的非零纯 $w$ 面积系数必为 $-eg C(Af)'$，且必须有 $2Cf'+C'f=0$，因为 $g=0$ 已使常数行消失。

由后一式得 $(C f^2)'=0$。非零面积还要求 $Cf\ne0$，故 $C$ 和 $f$ 都是非零常数。这给 G7016 另一项矛盾，因为那里要求 $\deg C=5$。此法也能独立复核此前并列权情形中非恒定修正的一支。
