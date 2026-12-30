# 正根的个数还能精确确定

## G4355a　根随 x 严格右移

将 G4353 的根写成 $y_i(x)$。因单根，局部可微，按次序可在 $(0,1)$ 连续跟踪。将 $P_M$ 除以最高系数成为首一多项式 $p$，令 $Q=p/(y-y_i)$，以 $\langle\ ,\ \rangle$ 表示 G4352 的内积。对 $\langle p,Q\rangle=0$ 关于 $x$ 求导，因 $Q_x$ 次数小于 $M$，且 $w_k'=k w_k/x$，得
$$
     0=\langle p_x,Q\rangle+\langle p,yQ\rangle/x
      =-y_i'\langle Q,Q\rangle+\langle p,p\rangle/x .
$$
第二个等号用 $p_x=(y-y_i)Q_x-y_i' Q$。在任意内闭区间权重指数衰减，求导逐项合法。因此 $y_i'>0$。

## G4355b　端点极限

$x\to0$ 时，$P_M(y)$ 趋于 $(-1)^M\binom yM$，有 $M$ 个不同的根，故 $y_i(x)\to i-1$。$x\to1$ 时，$P_M(y)$ 在每个有界的 $y$ 区间上一致趋于 $(C)_M/M!$，所以所有根发散。

对固定 $A$，$H_M(A,C;x-1)$ 在 $(0,1)$ 内不同根的个数恰为
$$
                      \min\{M,\ \max(0,\lceil A-C\rceil)\}.
$$
这些根都是单根，因为 $y_i'(x)>0$ 且对应的 $y$ 根也是单根。整数端点不重复计入。
