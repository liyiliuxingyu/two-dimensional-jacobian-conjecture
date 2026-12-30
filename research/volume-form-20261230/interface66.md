# 先分清两项任务

## G3888a　只取目前可用的输入

接续 [G3887](../double-model-20261230/breakpoint65.md)。用 $U,V$ 分别表示高、低次坐标，互素的次数比为 $p:q$，$p>q>1$。设潜在 Keller 对的一个中间层对目标次数为 $2p<n<3p$，对目标仿射平面取有限正规化 $Z$。记
$$
       \omega=dV\wedge dU,\qquad
       X=Z\setminus\bigcup_i D_i,\qquad
       \operatorname{div}_Z\omega=\sum_i\lambda_i D_i .
$$
$D_i$ 只取真正分歧的素曲线，$\lambda_i>0$。外积的顺序是为了配合旧反向方程，差一个符号不改变阶。我们先复核两处极限，再审查第二十九、三十卷的假设能否替换。

只有在明确取 $b=\deg_V D_{\rm quad}=1$ 后，才用
$$
   W=h-c_*,\quad Q=(z+\zeta)/W,\quad f=WQ^2-\beta Q,\quad
      \beta=2\zeta,\quad V=f-P_1(W).
$$
这里 $D_{\rm quad}$ 是二次方程右端，后面的 $D(f)$ 另指 [G3881](../double-model-20261230/sreg65.md) 的多项式。

## G3888b　换算表

沿用 $M=m=2a+1,\ e=2p/(qm-1)$，令 $b_0=me$，暂不以 $b_0$ 表示首项的平移量。旧 [G593](../reconstruction-20261220/determinant29.md) 中的 $U,V,w,Y,r,b$ 依次换成这里的 $V,U,W,Q,e,b_0$。该章原先另有 $q>2$ 和一个二次首因子的限制。凡是只用四生成元环的论证，下文逐项核对输入，不据记号相似删除条件。

结论仍按手写证明候选处理。局部形式化以及对旧步骤的逐式核对均未覆盖一般猜想。
