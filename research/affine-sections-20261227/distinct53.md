# 不同的核给出独立的交错作用

## G2538a　先排除包含

令 $N_i=\ker\pi_i$。若 $N_j\subsetneq N_i$，则 $P_j$ 有非平凡正规子群 $N_i/N_j$ 且相应商为 $P_i$。由 [G2308](../mixed-traces-20261227/kernels51.md)，这个正规子群含 $A_j$，故商阶至多二，矛盾。

所以对每个 $i$，其余各核在 $P_i$ 中像均含 $A_i$。取逐次交换子，得到
$$
       \pi_i\left(\bigcap_{j\ne i}N_j\right)\supseteq A_i .
$$
空交取 $H$。由此 $H$ 在全部 $P_i$ 中的联合像包含 $\prod_i A_i$。可能相关的各个符号不影响此结论。特别 $\prod_i |A_i|$ 整除 $|H|$。

## G2538b　限制到正规子群的导群

取 $D\lhd H$，令 $B=[D,D]$。对 $\pi_i(D)\ne1$ 的指标，
$$
                        \pi_i(B)=A_i .
$$
对任意两个这样的不同指标 $i,j$，由 $[D,N_j]\subseteq D\cap N_j$，有 $\pi_i(D\cap N_j)\supseteq A_i$。再取 $[D,D\cap N_j]$，得
$$
                       \pi_i(B\cap N_j)= A_i .
$$
故这些满射限制在 $B$ 上后仍具有不同的核。这样可在分块的每一层同时处理所有不能向上分解的商。
