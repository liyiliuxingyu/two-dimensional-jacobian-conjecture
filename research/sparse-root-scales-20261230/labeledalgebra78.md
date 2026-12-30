# 对列作带标记的乘法

## G4887a　截断代数

用形式字母 $y_1,\ldots,y_s$，把系数列记为 $f=\sum_{\nu\in\Lambda}y^\nu f_\nu$。第 $\nu$ 项的 $x$ 次数截断在 $m_\nu$，乘法后按同一规则截断。等价地只保留 $x^k y^\nu$ 中 $k+d_\nu\le M$ 的项。被舍去的一切单项式再乘任何项仍被舍去，所以乘法结合。取
$$
              \|f\|=\sum_{\nu\in\Lambda}\epsilon^{n_\nu}\|f_\nu\|_{m_\nu},
                       \qquad 0<\epsilon\le1 .
$$
由商范数向低阶截断不增，且 $m_{\nu+\eta}\le\min(m_\nu,m_\eta)$，这个范数次乘。令 $S$ 按列作用为 $S_\nu$，则 $\|S\|\le4$。

## G4887b　去掉增长因子后的等式

按 G4882 的列置
$$
      f_\nu=\frac{F_\nu}{H^2 D_*^{A n_\nu}},\qquad
              W=1+\sum_{i=1}^s y_i\frac{\mu H_i}{H D_*^A}.
$$
清去每列的 $x^{d_\nu}H^4D_*^{A n_\nu}$，由 G4886 得
$$
                     f^2=S\big((1-2\beta)W^4+2\beta W^2 f\big).
$$
因 $n_\nu$ 和 $d_\nu$ 在列乘法下可加，该变换逐项正确。$x$ 次的平移已放在 $L_\nu^0$ 内，不能在右边再乘一次 $x^{d_\nu}$。
