# 两级取首项排除下标缺失

## G2934a　先取分裂权再按自由变量取最高次

对 G2933 的同一组余式，在 $r_*$ 首先按 $Z$ 极阶、再按首系数的 $w$ 无穷次数取有序对，采用字典顺序。加法的次数不超过较大者，乘法次数相加。G2854b 的论证原样可用。具体地，写
$$
       \prod_\zeta(T-T_\zeta)=\sum_i A_i T^i,\qquad
       \mathbf f=\min_{i\ge1,\ A_i\ne0}
                    \frac{\mathbf d A_0-\mathbf d A_i}{i},
$$
则 $\mathbf f$ 恰是所有余式的最小次数对。证明只需在倒数的基本对称式中取有最小次数对的标号全体组成的唯一乘积。

第一坐标最小的每个余式都满足 G2933b，因此
$$
                        \mathbf f=(\nu W_*,M\nu).
$$
各 $A_i$ 是有限 Laurent 多项式，对它们的次数对作 $(a,b)\mapsto a+\varepsilon b$，当 $\varepsilon>0$ 充分小时同时给出 $r_*+\varepsilon$ 的实际次数，有限个比较也都不变。由 $U$ 的相同计算，
$$
               f(r_*+\varepsilon)=\nu(W_*+M\varepsilon)
                                      =\nu W(r_*+\varepsilon).
$$

## G2934b　只能是全局常数的非零下标

若 $\nu\notin\Lambda$，改用门槛 $\sigma=\nu$ 仍是同一组余式。因 $\tau(r_*+\varepsilon)<\nu$，G2855 要求上式严格小于 $\nu W(r_*+\varepsilon)$，矛盾。故 $\nu\in\Lambda$。由此证明 G2932。整个计算中不用在两个区间独立指定同一个根标号，也不用在变化的权上逐项传送一个无穷展开。
