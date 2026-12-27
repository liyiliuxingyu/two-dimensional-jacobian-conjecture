# 推前和拉回给出精确的秩公式

## G338a　所有次数的整数矩阵

沿用 [G333](intermediate20.md) 至 [G336](parity20.md)。次序固定为 $s$ 条第二类原边界 $D_i$ 和 $t$ 条不同的像 $C_j$。把除子写成行向量，令 $B$ 为 $s\times t$ 矩阵，第 $i$ 行为 $f_i\mathbf e_{j(i)}$。令 $M$ 为 $t\times s$ 矩阵，令 $V_{Ai}=\operatorname{ord}_{D_i}(P_A)$，则
$$
 \begin{aligned}
 M_{ji}&=e_i\,\delta_{j,j(i)}-\sum_{g(A)=C_j} V_{Ai},\\
 Q_A&=d_A\mathbf e_j+V_A B\quad(g(A)=C_j),\\
 R_j&=\sum_{g(A)=C_j}Q_A .
 \end{aligned}
$$
和式只对普通原像求和。$M$ 表示在 $\operatorname{Cl}(S^\circ)$ 的边界基中 $g^*[C_j]$ 的坐标，因 $[A]=-\sum_i V_{Ai}[D_i]$。$B$ 表示边界推前，暂以 $C_j$ 为形式生成元。$Q$ 即 [G335](rank20.md) 的关系矩阵，$R$ 为其按像分组的行和。

有以下**整数恒等式**。
$$
      MB=bI_t-R,\qquad QM=0,\qquad QR=bQ,\qquad R^2=bR .    \tag{338}
$$
第一式逐行使用 (333) 的总片数。第二式因 $Q_A$ 是 $P_A$ 的主除子推前，即函数域范数的主除子，拉回仍为主除子。具体地，在每条像曲线的离散赋值环上，范数的阶等于上方各阶乘剩余次数之和，推广到有理函数用商即可。最后两式由前两式右乘或求和得到。

## G338b　上界总能取到

在有理数域上有
$$
 \ell=\operatorname{rank} M=t-\operatorname{rank}Q
       =t-\operatorname{rank}R,\qquad
 \operatorname{tr}R=b(t-\ell).                              \tag{338a}
$$
而在特征不整除 $b$ 的任何域中，$Q,R$ 的行空间相同，$R/b$ 为投影，$\ker(\cdot M)$ 为其像。确实 $R$ 的每一行都在 $Q$ 的行空间中，反向用 $QR=bQ$。若 $uM=0$，则 $bu=uR$。又 $RM=0$，故得核空间等式。因而只需证 $\ell=\operatorname{rank} M$。

用有理系数局部有限同调。开闭正合列及 $U=\mathbb A^2$ 给
$$
                 H^{\rm BM}_2(S^\circ)=\bigoplus_i\mathbb Q[D_i].
$$
故在此基下，除子类的循环类映射是同构。主除子在此同调为零，见 G335b。$g_*$ 在二阶局部有限同调上满射，因其对偶即 G335a 已证明单射的紧支撑上同调拉回。于是 $[C_j]$ 生成 $H^{\rm BM}_2(W^\circ)$。对行向量 $u$，若 $uM=0$，则把拉回的除子推前得 $b\sum_j u_j[C_j]=0$。反过来若 $\sum_j u_j[C_j]=0$，由 $W^\circ$ 光滑，对应除子的第一陈类在普通二阶上同调中为零。先清掉分母，再拉回线丛并与 $S^\circ$ 的局部有限基本类作帽积，即得 $uM=0$。最后一步也可先删去 $S^\circ$ 的有限奇点，在光滑部分用对偶，再由开闭正合列补回。故两种关系的核相同。由 $W^\circ$ 光滑及 G335a，二阶局部有限同调维数为 $\ell$。迹公式由投影得到。

## G338c　整除性与一个特殊矩阵

由 $R/b$ 在 $\mathbb Z[1/b]$ 上已是投影，其像为自由直和因子，故模任意素数 $p\nmid b$ 时 $Q,R$ 的秩都等于 $t-\ell$。将 (335) 代入给出不含 $\ell$ 的迹检验
$$
              \operatorname{tr} R=b(t+1)-1-\sum_{i\in I} w_i .
$$
它没有把 (336b) 中的整数行格擅自换成有理行空间。

特别若每个 $C_j$ 各有一条 $e_i=b-1,\ f_i=1$ 的原边界及一条次数一的普通原像，按对应顺序排好，有
$$
 \begin{gathered}
      s=t,\qquad Q=R=I_s+V,\qquad M=(b-1)I_s-V,\\
      V^2=(b-2)V+(b-1)I_s,\qquad
      \operatorname{tr}V=(b-1)s-b\ell .                    \tag{338b}
 \end{gathered}
$$
这对普通原像在仿射平面上是否完整没有要求。下文用这个式子限制多条曲线的集体位置。
