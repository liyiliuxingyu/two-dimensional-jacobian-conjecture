# 接触公式和等号时的新平面

## G607a　逸出图内的两种根数

保持 $I_\gamma$ 为空。在一般 $w$ 上，由 (595a) 在 $Y=\infty$ 解 $x=t-\gamma$ 得 $mL$ 个根。在其中一支上
$$
       Y\sim c\, w^{-a/m}x^{-1/(mL)},\quad
       \left.\partial_w z\right|_x=-xJ/t_Y
             \ \sim\ c'\, w^{1/m-1} x^{-\kappa},\qquad
                     \kappa=\frac{b+2}{mL} .
$$
此处及下文相差的常数均非零。由于 $z$ 是 $w,Y$ 的有理函数，代入反解级数可得
$$
      z=P(x)+x^{-\kappa}(c''w^{1/m}+\cdots) .               \tag{607}
$$
其中 $P$ 只保留高于 $\kappa$ 的极幂，系数为常数。说明为何本阶无额外常数。在开根域取 $w^{1/m}$，$x^{1/(mL)}$ 展开的首根系数为 $c w^{-a/m}$。变换 $w^{1/m}\mapsto\epsilon w^{1/m}$ 等同于把 $x^{1/(mL)}$ 乘 $\epsilon^a$，因首系数相同，后续由隐函数唯一决定。故 $x^{-\kappa}$ 的系数须乘 $\epsilon^{-a(b+2)}=\epsilon$。只有 $w^{1/m}$ 项符合。相同理由给 $P$ 的各幂分母都整除 $L$。

以 $z=P(x)+x^{-\kappa}v$ 代入 $w,T$ 关于 $z$ 的多项式。用 (607) 的超越剩余 $c''w^{1/m}$ 检验首项，就有
$$
                w\sim c_1 v^m,\qquad
            T\sim c_2 x^{(b+1)/(mL)}v^a .                    \tag{607a}
$$
第二式用 (593) 及 $T\propto J^{-1}$。这说明每个这样的图内，$w,T$ 的根数分别为 $m,a$。在 $w$ 取一般非零值的方程上，图内恰有 $m$ 个简单根。$P$ 的分母整除 $L$，从初始一支旋转出的 $mL$ 个根至多给 $L$ 个不同的截断，每个不超过 $m$ 个根，故恰有 $L$ 个不同的截断，记为 $P_\alpha$。

有限图与这些图不重叠。如果 $P_i-P_\alpha$ 的极幂不超过 $\kappa$，把有限图代入 (607a)，$w$ 在有限图的剩余就会为常数，矛盾。因此 $p_{i\alpha}=-\operatorname{ord}(P_i-P_\alpha)>\kappa$。由 (596a)、(597)，全部有限图加上这些图恰好用尽 $B,N$ 个根。

## G607b　一个有符号的接触等式

在有限图 $i$ 的一般 $v$ 处取 $w,T$ 的首一因子乘积，得到
$$
 \begin{aligned}
       d_w&=\sum_j K_j p_{ij}+m\sum_\alpha p_{i\alpha},\\
       d_T&=\sum_j N_j p_{ij}+a\sum_\alpha p_{i\alpha}.
 \end{aligned}
$$
这里 $d_w,d_T$ 是首系数的零阶，乘积中的极幂按 (606a) 带符号计。相消得
$$
          H=-\Delta_i/h_i+\sum_{j\ne i}\Delta_j p_{ij} .      \tag{607b}
$$
这条等式对任意 $I_\gamma$ 为空的情形成立。

现在恢复 $B=b+1$。此时 $H=a/h-(a+1)$，每个 $\Delta_i$ 为正整数。若有至少两张有限图，则各 $\Delta_i/h_i>-H$。$h\ge2$ 时 $-H\ge1+a/2$，仅两张图已超过 $\sum_i\Delta_i=a$。$h=1$ 时 G605b 有 $\Delta_i=h_i=1$，同样不可能。故必只有一张图，$\gamma$ 纤维仅一条重一直线。此时 $\Delta_i=a$，由 (607b) 得
$$
   h=a,\quad g=(mr+1)/a,\quad a\mid r+1,\quad
      A=B+g+b+1=mg,\qquad X^\circ\simeq\mathbb A^2 .           \tag{607c}
$$
最后一式由整个仿射底上无退化值及 G238a 得出。这里还需核对无穷纤维究竟有几条轴。
