# 在每个连通部分上取范数

## G2141a　改回三类局部图

下面取消单轴及无分裂假设，同时纳入高重根开出负幂后的各组。使用 [G468–469](../widths-20261220/slice25.md) 的一个实际局部图
$$
 \begin{gathered}
  X^{pL_0}U=cZ^{pm}+O(X),\qquad
           dU\wedge dV=\gamma\,dX/X\wedge dZ,\\
   X=\rho^{a_i},\qquad Z=P_i(\rho)+\rho^{e_i}v,\qquad
      \deg P_i<e_i,\quad P_i(0)=0 .
 \end{gathered}                                                \tag{2141}
$$
$X$ 是该局部图的底变量，包括先开根的情形。$c,\gamma$ 非零，$a_i,e_i>0$，不要求 $P_i$ 非零。取原平面层。轴像参数的 $U$ 次数为 $d_i=p k_i$，轴到像的次数为 $f_i$，截断稳定子的阶为 $j_i$，置
$$
        D_i=j_i f_i d_i,\qquad
        d_c=\gcd(pL_0,\{f_i d_i\}_i),\qquad
                      pm=\sum_i a_i f_i d_i .
$$
$D_i$ 是图上 $U(0,v)$ 的次数。G468c 的 $\beta$ 与这里的 $d_c$ 满足 $d_c=p\beta$。第三类图须按 [G467a](../widths-20261220/positive25.md) 固定一个负幂代表，不能再乘一次开根数。

## G2141b　固定一块而非整个截断

固定一般大值 $U=S$。由 [G469](../widths-20261220/residue25.md)，光滑化且补齐轴点后可取一个连通部分 $\mathcal C$，其目标盘坐标为
$$
                      W=S(V-\Psi(S)),\qquad |W|\le C .
$$
这里 $\Psi$ 含严格早于 $S^{-1}$ 的全部项。$C>0$ 固定且充分小。该部分上 $W$ 的次数为 $n_c=pL_0/d_c$。记 $P$ 遍历其中所有 $X=0$ 的点，记 $i(P)$ 为所属轴，令 $a_P=a_{i(P)}, e_P=e_{i(P)}, D_P=D_{i(P)}$。$W_P=W(P)\to0$。每条轴给 $f_i d_i/d_c$ 个这样的点，故
$$
                       \sum_{P\in\mathcal C}a_P=pm/d_c .
$$
一个截断可以有多块。本节所有求和都在所选的一块之内，不能先把多个同截断连通部分混在一起。
