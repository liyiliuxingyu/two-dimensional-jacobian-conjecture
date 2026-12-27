# 一次读出全部权重和截距

## G2694a　从导数的零点读出

在 G2693 记 $v_\alpha=\operatorname{ord}_\alpha A$，则 $Q-Q(\alpha)$ 在 $\alpha$ 的阶为 $r_\alpha=1+kv_\alpha$。选入恰当 $Q(\alpha)^t=1$。因此
$$
 \begin{array}{c|cc}
                       &B_i=b&e_i\\ \hline
        \text{选入}&v_\alpha+Jr_\alpha=J+Ev_\alpha&Er_\alpha\\
        \text{未选}&v_\alpha&r_\alpha
 \end{array} .
$$
未选情形仅取 $v_\alpha>0$。一个普通点也可能给出指定的某个临界值，选入条件仍要检查 $Q(\alpha)$ 本身。每个指定方向按 $r_\alpha$ 加权恰有 $R$ 个原像。

## G2694b　独立核算矩阵

全部非对角项为 $k$，对角为 $k+1/b$。故 $\mathsf K\mathbf B$ 恒等于 $1+kK=nR$。令 $p_\alpha=v_\alpha$，则
$$
                 (\mathsf K\mathbf p)_\alpha=kg+v_\alpha/b .
$$
未选时为 $R$，选入时为 $R-Je_i/(E b)$。由可逆性，这正是 (2670) 的唯一权重。特别取 $A=\prod(z-\alpha)^{v_\alpha}$ 就能指定所有正权位置及其大小，各点是否选入还要由积分值判断。共同节点处 $x=D$，放大数为 $r_\alpha$，活动后继截距为 $r_\alpha$。这验证了 G2684 的逐叶式。
