# 第三个降次量给有理函数

## G940a　零次项也要包括

回到 (933a)。这里用另一种常数项规范。给 $U$ 加常数 $\delta$，则 $G,C$ 都加 $\delta$。新 $r_2$ 为旧 $r_2-p\delta r_0/2$，$J_*$ 相应减去 $p\delta K_0/2$。故取 $\delta=2b/p$ 可令 $b=0$，不改变 $J,h,P$ 或 (930)–(930b)。此后 $Y$ 是平移后的平方根。令 $r_3=[Y^{p-3}]V$，并记
$$
       \Lambda=(m+1)/W,\quad \mathcal A=W^{m+1}P^m=WA^m,
             \qquad \nabla=\partial_W-\Lambda-mP'/P .
$$
于是 $\nabla(T)=\mathcal A(T/\mathcal A)'$。$p-3$ 是非负偶数，$r_3$ 是有理函数。具体地，写 $\widetilde V_j=[v^j]V(W,h+v)$，则
$$
       r_3=P^{2-m}\widetilde V_{p-3}
                       -(m-1)G P^{1-m}\widetilde V_{p-1}.
$$
该式对 $m=2$ 也成立。由 G932b，比 $v^{2m-3}$ 时括号幂给
$$
                 2m(m-1) h\big(p h^2/3-z\big) .
$$
而 $v^{2m-1}$ 项给 $2m h$，除去 $v$ 后展开到下一项还须乘 $-(m-1)G$。故
$$
  \boxed{\begin{gathered}
       K_3=-\mathcal A\, r_3/(\kappa m(m-1)),\\
       \nabla(K_3)=h\big(p P h^2/3-zP-G\big).
  \end{gathered}}                                             \tag{940}
$$

## G940b　两个端点的阶

由 (930a)，$h=O(W),G=O(W^{-1})$，故 $r_3=O(W^{-1})$，$K_3$ 在原点正则。右端在无穷点的次数至多 $2m+5$。算子 $\nabla$ 在最高次只可能于 $\deg\mathcal A$ 共振；因而可在 $K_3$ 中减去 $\mathcal A$ 的常数倍，保持 (940)，使 $\deg K_3\le2m+6$。这里在有理函数上比较次数，尚未去除非零根处的极点。
