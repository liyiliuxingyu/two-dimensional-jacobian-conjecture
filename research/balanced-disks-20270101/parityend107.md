# 每一底值的偶数条件

## G7174a　一个最小分母的奇偶关系

记 $r\theta=p/l$ 既约，$N=lj$。则
$$
             N(N-1)r\theta\equiv N-N/l\pmod 2 .
$$
若 $l$ 奇，右侧偶，左侧为 $j(lj-1)p$ 也偶。若 $l$ 偶，$p$ 为奇数，两侧均与 $j$ 同余。这里允许 $p$ 为负或零，零时 $l=1$。

## G7174b　恢复局部行列式奇偶

由 G7173，
$$
  B_0\nu(a_0)+\sum_O\big(rN(\theta-1)+N/l\big)
   \equiv\sum_O\big(-N(N-1)r\theta-(r-1)N-rN+N/l\big)
                \pmod2 .
$$
右侧由上节为偶数。于是直接从高度等式、中心共轭和最小分母恢复 G7171 第一层的整性。对所有底值求和就有 $H'$ 偶，亦即 G7172。

写 $H'_c=\sum_{O\mid c}(e'_O-1)N/l$，则还有
$$
                       H'_c\equiv B_0\nu_c(a_0)\pmod2 .
$$
无穷处 $\varepsilon_c-1=-2$ 不改变同余。此处不要求局部剩余能由实际全局函数同时实现。
