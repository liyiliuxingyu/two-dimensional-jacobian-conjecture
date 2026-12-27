# 同时分离时的两个尺度

## G952a　回到单底值

取 [G899](../single-20261221/circles35.md) 的所有假设，不要求 $q=2$。设有 $r\ge2$ 个不同截断，$l_i=L$ 都相同，$u=rL$，且各对截断的距离次数均为 $\sigma$。令 $n=cqL$。按 [G900](../single-20261221/lengths35.md)，各组内部的次数上界都是
$$
   \nu=1/L-(r-1)\sigma,\qquad d=\sigma-\nu=r\sigma-1/L>0 .
$$
还有 $\sigma<c-1$。事实上 $W=-ty=-t^{1-c}Z$，由 [G734](../trees-20261221/arms32.md)，各图在 $W$ 中的两两差都趋零。这里只使用在一般纵参数上的估计。故 $b=c-\sigma-1>0$。

## G952b　把两端的次数放在同一式中

把 (899) 的 $F(t,Z)$ 按全部 $Z$ 根的平均值平移为 $\Phi(t,X)$。这个平均值是多项式。记
$$
      s=1/t,\qquad z=s^\sigma X,\qquad
                  P(s,z)=s^{rn\sigma}\Phi(s^{-1},s^{-\sigma}z) .
$$
$P$ 的根有界，组间极限不同，组内根差至少有 $d$ 阶。对前目标作 (899) 的常数平移和缩放，仍记为 $U$。于是
$$
    U=s^{-nd}P(s,z),\qquad
          dU\wedge dV=\kappa s^{c-\sigma-2}\,ds\wedge dz .
$$
确实 $rn\sigma-cq=nd$，体积式来自 $dt\wedge dy=t^{-c}dt\wedge dX$。故 G951 适用。所用 $V$ 只需有限开根后的 Laurent 展开。
