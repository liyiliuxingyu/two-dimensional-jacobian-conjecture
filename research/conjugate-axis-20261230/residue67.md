# 复核反向端点的留数

## G3969a　为什么差形式可以逐项积分

独立检查 [G3924](../volume-form-20261230/lastw66.md) 至 [G3925](../volume-form-20261230/residue66.md)，本章单独采用那里 $b=1$ 的图。四个生成元限制在 $W,Q$ 平面时全为多项式。$d(V\,dU)=\omega=C Q^\epsilon dW\wedge dQ$，所以
$$
          V\,dU-C W Q^\epsilon dQ
$$
是闭多项式一形式。对沿射线 $(W,Q)\mapsto(uW,uQ)$ 的拉回，积分 $du$ 分量从零到一，可得多项式原函数。于是限制到任意亚纯参数曲线后，差的留数为零。这一步必须在整个多项式平面取原函数。

## G3969b　正负号与零根

固定 $S\ne0$ 时，$u=1/Q=D(f)/S$，$W=f u^2+\beta_1 u$。直接有
$$
     WQ^\epsilon dQ=-f u^{-\epsilon}du-\beta_1u^{-1-\epsilon}du.
$$
$V\,dU$ 在此图正则，因为四个生成元 $W,WQ,f,S$ 都正则。由 $u$ 在 $c$ 处的零阶 $l_c$，$\epsilon=0$ 给 $-\beta_1 l_c=0$，$\epsilon=1$ 给 $-c l_c=0$。后一项中 $(f-c)\,du/u$ 正则，$du/u^2$ 有单值原函数。与旧计算一致。这里 $\beta_1$ 是平面图常数，与 G3968 的底值 $\beta$ 无关。没有用这一复核去假定以下对合情形必为 $b=1$。
