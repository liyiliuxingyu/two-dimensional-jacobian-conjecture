# 中间曲面第二同调的上界

## G335a　按不同的第二类像计数

沿用 G333–334，令 $s=|I|$，$C_1,\ldots,C_t$ 是第二类的不同像曲线。则存在整数 $\ell$ 满足
$$
 \begin{gathered}
       \ell=b_2(W^\circ),\qquad 0\le\ell\le t\le s,\\
              1+\sum_{i\in I} w_i=b(1+\ell).                  \tag{335}
 \end{gathered}
$$
与 [G73](../boundary-20261215/general8.md) 相比，这里使用所有第一类曲线，还按第二类曲线的不同像限制第二 Betti 数。证明不需中间层的交型已知。

取有理系数紧支撑上同调。由 $S^\circ=U\sqcup\bigsqcup_{i\in I}D_i$ 的开闭正合列，
$$
 H_c^2(S^\circ)\simeq\bigoplus_{i\in I} H_c^2(D_i)
                  \simeq\mathbb Q^s,\qquad
 H_c^4(S^\circ)=\mathbb Q ,
$$
其余均零。有限态射 $g:S^\circ\to W^\circ$ 的拉回在紧支撑上同调单射。确实对非零类 $\alpha\in H_c^j(W^\circ)$，因 $W^\circ$ 光滑，可取普通上同调类 $\beta$ 使 $\alpha\smile\beta$ 对基本类积分非零。拉回后积分乘以 $b$，因为固有映射将 $S^\circ$ 的局部有限基本类推到 $b[W^\circ]$，可在开稠密的覆盖部分核对。这里无需 $S^\circ$ 光滑。故 $\chi_c(W^\circ)=1+\dim H_c^2(W^\circ)=1+\ell$。

在上面 $H_c^2(S^\circ)$ 的坐标中，$g^*\alpha$ 在第 $i$ 项的积分等于
$$
                f_i\int_{C_j}\alpha|_{C_j},\qquad g(D_i)=C_j .
$$
这是曲线有限映射对基本类的推送，即使 $C_j$ 有自交也成立。因而拉回像包含在至多 $t$ 维的子空间中，给出上界。代入 (334) 得 (335)。

## G335b　还可用原平面上的多项式关系降秩

在 $S^\circ$ 内取一条一般点属于 $U$ 的素曲线 $A$，其仿射部分在 $U$ 的不可约方程记为 $P_A$。若 $g(A)=C_j$，令 $d_A$ 是其到 $C_j$ 的次数。对任意 $\alpha\in H_c^2(W^\circ)$，令 $z_j=\int_{C_j}\alpha|_{C_j}$，则
$$
            d_A z_j+\sum_{i\in I}\operatorname{ord}_{D_i}(P_A)
                                 f_i z_{j(i)}=0,\qquad
                      C_{j(i)}=g(D_i).                        \tag{335a}
$$
这是因为 $P_A$ 的主除子为 $A+\sum_i\operatorname{ord}_{D_i}(P_A)D_i$，其局部有限同调类为零。可在 $S^\circ$ 的光滑部分用平凡线丛的第一陈类证明这一点，再删补有限奇点不会改变二阶局部有限同调。或先解消，取总主除子再推回，压到点的例外曲线没有二阶贡献。最后把 $g^*\alpha$ 与该除子配对。

每个第二类像至少有这样一条 $A$。把式 (335a) 的行堆成 $t$ 列的整数矩阵 $Q$，则
$$
               \ell\le t-\operatorname{rank}_{\mathbb Q}Q .
$$
这里要用原平面上的既约曲线逐条计算。直接以像曲线在目标的方程代入，可能同时含其他原像或第一类数据，不能把它当成某一条 $P_A$。特别若 $t=1$ 且任一行非零，则 $1+\sum_{i\in I}w_i=b$。

## G335c　只有一条第二类原边界时

此时 $t=s=1$，记此边界为 $D$。有
$$
                 w_D=b-1\quad\text{或}\quad w_D=2b-1 .
$$
若为后一种，设 $g|_D$ 次数为 $f$，则所有遇 $U$ 且支配 $C=g(D)$ 的素曲线都满足 $f\mid d_A$，并且
$$
         \operatorname{ord}_D(P_A)=-d_A/f<0 .
$$
由 (333) 相加得 $f\mid b$。这一结论把一个上同调秩的等号转为每条仿射多项式的严格极点条件，并未排除后一种情形。
