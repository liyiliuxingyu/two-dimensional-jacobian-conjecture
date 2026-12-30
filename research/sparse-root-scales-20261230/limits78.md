# 每一列在无穷远的代数函数

## G4891a　恢复原来的因子

对 G4890 得到的平方根各列，加上代表 G4888 误差且最大模为 $O(|\beta|)$ 的圆盘函数，记和为 $\widehat f_\nu$。取
$$
                   \widehat F_\nu=H^2 D_*^{A n_\nu}\widehat f_\nu .
$$
则 $\widehat F_\nu$ 与 $F_\nu$ 的前 $m_\nu+1$ 项相同。由 G4856、G4885，在 $u=K+iy,\ |y|\le\pi q$ 上，
$$
    |\widehat F_\nu(e^{-u/q})|/\mu^2
                   \le C (1+|y|)^{2r_0-2+A n_\nu}.
$$
有限列允许取统一的增长指数。

## G4891b　去掉人工引入的增长因子

在同一垂线上固定 $u$，有
$$
   \frac{\widehat F_\nu(e^{-u/q})}{\mu^2}\longrightarrow
             A_\nu(u)=[z^\nu]\sqrt{\sum_{\eta\in\Lambda}z^\eta R_\eta(u)} .
$$
确实，平方根底式的第 $\eta$ 项含 $H^{-4}D_*^{-A n_\eta}$，乘积中 $D_*$ 的指数相加，在恢复 $F_\nu$ 时恰好消去。$H^2/\mu^2$ 的极限是 $P_*^2$，第零列取 $\sqrt{R_0}$ 在无穷远渐近于 $P_*^2$ 的支。其余各列可对非零标记逐次展开，极限运算只含有限和与这个非零支的除法。

这里不含 $x^{d_\nu}$。那一项在测试时另给 $e^{-\delta_\nu u}$。
