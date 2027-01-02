# 从非零极限坐标确定整数段

## G4929a　指标和真正的极限

设 $0<\delta_1<\cdots<\delta_s\le1$。对 [G4895](../sparse-root-scales-20261230/normalvectors78.md) 的实际极限向量，固定一个平移量 $0<\lambda\le2$，其中存在非零普通列坐标。这样的 $\lambda$ 必存在，因零列与单独的修正列均不能支撑关系。令 $n$ 是这些坐标的最大总次数，记
$$
 \begin{aligned}
 I&=\{\nu\in\mathbb Z_{\ge0}^s:\ \delta\cdot\nu=\lambda,\ |\nu|=n\},\\
 I_*&=\{\nu\in I:\ v_\nu\ne0\}.
 \end{aligned}
$$
在 [G4896](../sparse-root-scales-20261230/delayedlaplace78.md) 乘以 $R_0^n$ 并在每个 $V$ 的根 $u$ 代入，得到
$$
             \sum_{\nu\in I_*} v_\nu
               \prod_i \frac{(k_i C(\delta_i,u))^{\nu_i}}{\nu_i!}=0,
                    \qquad k_i\ne0 .
$$
修正列只在 $\lambda=2$ 出现，此时 $n\ge2$，故也消失。于是 $|I_*|\ge2$。

## G4929b　完整性

设 $I_*$ 共线。取该直线的原始整数方向 $a$。其坐标最大公因数为一，故线上任两整数点之差是 $a$ 的整数倍。由 $\sum a_i=\sum a_i\delta_i=0$，两种符号都出现。该直线与 $I$ 相交为整数段 $b+ja,\ 0\le j\le l$。

取极限前相邻坐标之比为同一非零数 $t_q=\prod z_i^{a_i}$。至少两个位置的极限非零，故相应的正整数幂有非零有限极限。再取子列可设 $t_q\to t\ne0$。从任一非零位置向两边逐步相乘或相除，整段都有非零极限。这个推理也适用于 $I$ 中另有线外零坐标的情形。
