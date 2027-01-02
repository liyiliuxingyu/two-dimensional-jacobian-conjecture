# 首次权重和多图整性的复算范围

## G6788a　形式步骤

[WeightSwitch.lean](WeightSwitch.lean) 在自然数中核对 $e\mid pB,\ qB\equiv1\bmod e$ 蕴含 $e\mid p$，以及两个不同余类的整除障碍。另在有理数上核对 G6782 的两处权重不等式、G6783 的严格比较、G6784 的换比和 G6786 的一次项排除。共七条定理，见[日志](weightswitchlean.log)。形式化从权重关系开始，面积推导仍为手证。

## G6788b　精确样本

[weightcheck102.py](weightcheck102.py) 以 $P=1+Y^e$ 和相应积分核构造 110 组满足归一面积方程的首面。又用
$$
        B=s^t y-1,\qquad
        F=B^k\big((B^e-(-1)^e)/s^t\big)^q,\quad 0\le k<e
$$
检查 270 组同时正则的首项下界可以取等。任一旋转只把 $B$ 乘单位根。另验 43543 组放宽后的次数比较，见[日志](weightcheck.log)。取等样本只含一个多项式，未构造其 Keller 搭档。
