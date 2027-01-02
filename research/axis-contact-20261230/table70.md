# 二次加高幂的结论与验证

## G4247a　斜率极点的完整局部表

在 G4224、G4228 的假设和记号下，$V=X^2+Y^s,\ s\ge3$ 时，若 $b_R>0$，恰有以下三种类型。表中 $j_R$ 为首个非整倍阶。
$$
 \begin{array}{c|c|c|c|c|c}
    \text{位置}&\text{附加条件}& k&j_R& b_R & \mu_U\\ \hline
    2\nu<s & \nu m=s-1&2\nu&\nu&\nu&0\\
    2\nu=s & m=2,\ c^2=-\nu &2\nu&\nu+1&\nu-1&1\\
    2\nu>s & m=1 & s&1&s-1&0
 \end{array}
$$
这是对已存在的局部解的分类。G4241–4243 的形式存在性另要求可调整轴。按 [G4191](../mixed-cubic-20261230/localindex69.md)，三行用于分母计数的消耗 $m b_R$ 依次为 $s-1,s-2,s-1$。

## G4247b　复核范围

[equal70.py](equal70.py) 由最高次反解 G4232 的方程，检查 $325$ 个条件多项式及其递推，见[记录](equal.log)。[lift70.py](lift70.py) 由 G4238 的类直接检验 $5049$ 个导数互素条件、$459$ 个自由位置和 $579$ 组第二项公式，并试算四组高阶轴，见[记录](lift.log)。

[WeightedContact.lean](WeightedContact.lean) 核对十一条局部代数和整除关系，见[报告](weightedcontactlean.log)。以上程序不代替模长界、形式递推和全局应用的证明。
