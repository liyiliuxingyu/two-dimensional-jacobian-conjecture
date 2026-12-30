# 四生成元子环的整除判据

## G4265a　正次部分

给定任意非零多项式 $D$，取
$$
  f=WQ^2-\beta Q,\qquad S=QD(f),\qquad
         \mathcal R=\mathbb C[W,WQ,f,S] .
$$
将 $U\in\mathbb C[W,Q]$ 按 $W=f/Q^2+\beta/Q$ 改写成 $\sum_j u_j(f)Q^j$，各 $u_j$ 为多项式。则
$$
              U\in\mathcal R\quad\Longleftrightarrow\quad
                        D(f)^j\mid u_j(f)\quad(j>0).
$$
必要性由 $Q=S/D(f)$ 后每个生成元都在 $\mathbb C[S,S^{-1},f]$ 得到。若整除成立，从 $U$ 中减去所有正次对应的 $(u_j/D^j)S^j$，剩下的仍在 $\mathbb C[W,Q]$，且在固定 $f$ 的展开中只有 $Q$ 非正幂。

## G4265b　非正次部分

将余项写成 $\sum_{i=0}^d W^i p_i(Q)$。代回后 $f^d$ 系数为 $Q^{-2d}p_d(Q)$，所以 $\deg p_d\le2d$。对 $W^dQ^j$，若 $j\le d$，直接减去同系数的 $W^{d-j}(WQ)^j$。若 $d<j\le2d$，减去同系数的
$$
                          (WQ)^{2d-j}f^{j-d}.
$$
它的 $W$ 最高项恰为 $W^d Q^j$，且固定 $f$ 时无正 $Q$ 次幂。于是仍保留非正次条件，$W$ 次数严格下降，归纳即得。这一证明无需先用环的正规性。
