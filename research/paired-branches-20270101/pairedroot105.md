# 二次换底的两支都要计入

## G7018a　重算两组近根的距离

回到 [G7007](../conjugate-differences-20270101/splitfour104.md)，$B=2e+4,\ e\ge5$，双重图线 $b=1$。写 $x=w^{-2},y=\beta(w^{-2})+w^{e+2}z$，目标为 $P,Q$。原线有 $p$ 条一般 $U$ 根，原坐标 $y$ 有界。另有 $p$ 条满足 $y=\eta/x+O(1)$，$\eta\ne0$。后者来自尺度一的公共底 $Y(Y-\eta)$。平移后最高纵次一在归一高度归零前不能继续分裂，因为出现非零新根将要求严格介于零与一的整数极阶。

于是若记 $b_0=-w^{-e-2}\beta(w^{-2})$，两组的代表中心是
$$
                b_0,\qquad b_0+\eta w^{-e}.
$$
每组根相对代表中心误差均为 $O(w^{-e-2})$。$b_0$ 的最高项为 $\gamma w$，$\gamma\ne0$。取其 $e$ 个旋转，共有 $2e$ 组，每组 $p$ 条根，相同首方向内两组之差的极阶为 $-e$。

## G7018b　中心常数行的空间

由 [G7003](../conjugate-differences-20270101/firstbreakfour104.md)，剩余 $4p$ 条根全部为 $O(w^{-\lambda})$，其中
$$
       \theta=\frac{e}{4S-1},\qquad
       \lambda=e-2S\theta=\frac{e-\theta}{2}.
$$
$0<\theta<1/4$，故 $e\lambda>e+4$。且 $P(w,0)=H_\infty+\alpha w^{2k}$，$0<2k=2p\theta<e$。以下只用到常数行次数在此区间内，不需要计算第二目标的根。
