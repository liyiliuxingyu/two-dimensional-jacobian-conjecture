# 两种增长率之差与换片轨道

## G6490a　直接在上层计算

设 $T_F\to T_I$ 有限，令 $A_\gamma=\gamma^*\mathscr A_F$。交数可在光滑解消上用拉回计算。各 $A_\gamma$ 与边界交一，故任意两个之差在 [G6390](../companion-contacts-20261231/positiveboundary97.md) 的 $D_F^*$ 的正交补内。由 G6489 及自交数，
$$
 \begin{aligned}
 n r_I
    &=\left(\sum_\gamma A_\gamma\right)^2,\\
 r_I-nr_F
    &=-\frac1n\sum_{\{\gamma,\tau\}}(A_\gamma-A_\tau)^2 .
 \end{aligned}
$$
第二行对所有不同群元的无序对求和。每一差都属于 G6482 的 $Q_F$，因为两极化在例外曲线上也都交零。故非零数值差的平方至多负二。

## G6490b　额外的整数限制

设极化数值类的轨道有 $j$ 个不同值，每个出现 $n/j$ 次。上式给
$$
                     r_I-nr_F\ge n(1-1/j).
$$
实际上设稳定子阶为 $d=n/j$，以 $A_1,\ldots,A_j$ 列不同类。传递作用使各行交数总和相同，第一式得 $r_I=d\sum_i A_1\cdot A_i$，故 $d\mid r_I$。若 $j>1$，还需合并 $r_I-nr_F$ 的偶性。$j=1$ 恰好取等。
