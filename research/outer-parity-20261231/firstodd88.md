# 退化使最小奇标号变小

## G5651a　低偶标号已经消失

由 [G5640](../split-centers-20261231/ordercheck87.md)，可以取最小正偶标号 $m$ 满足 $\sigma_m\ne0$，且
$$
     o<m\le2g,\qquad M<mE<B .
$$
若 $K=0$，则 $\sigma_{o-u+4g}\ne0$，因 $\sigma_{o+4g}\ne0$。$o-u$ 为奇数，按 [G5628](../split-centers-20261231/quarterindex87.md) 加减 $4g$ 不改变不消失性，故 $\sigma_{o-u}\ne0$。又 $\sigma_{-n}=\overline{\sigma_n}$，因而 $|o-u|\ge o$。$u>0$ 给出
$$
                     u\ge2o,\qquad D=oE\le uE/2<M .
$$
最后一步由 $E>8a$ 得 $v>7a/4$，故 $uE/M=E/(16v)<2/7$。

## G5651b　要检查的降次区间

对第 $mv$ 行，直接考察 $Q_i^{mv}$ 的正指数。任一非零奇标号 $n$ 必须满足 $n\ge o$，从 $mv$ 到 $nv$ 的降次 $(m-n)v$ 不能被 $2v$ 整除。可是 $d=uv$ 本身是 $2v$ 的倍数。只须在
$$
                        1\le r\le(m-o)v<h
$$
查找首个偏离 $2v$ 的倍数的降次。

这里不能凭 $Q_i$ 的第一个修正就断言它后面的指数。要从原行列式得到修正项之间的关系。
