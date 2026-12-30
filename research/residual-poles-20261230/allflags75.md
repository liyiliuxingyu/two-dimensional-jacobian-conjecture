# 三组固定曲线必须分别处理

## G4673a　排除正的底乘子

若 $\epsilon=1$，则 $\chi=-1$，因 $A$ 非零。直线 $\mathcal L$ 不逐点固定。在 $b\ne0$ 上固定点要求 $f=1,w=0$。把 $w=b^j H$ 中所有 $b$ 因子提出，则 $j\ge1$，$H$ 既约，因为关于 $x$ 一次且本原。由 $H'=-f^j H$，[G4012](../conjugate-axis-20261230/fixedfactor67.md) 的约化固定方程 $F$ 无论是否含 $H$，都不能满足 $F'\mathcal J=F$ 的正指数要求。故 $\epsilon=-1$。

## G4673b　反号的底乘子

当 $\epsilon=-1$，在 $b\ne0$ 上固定点需要 $f=-1$。若 $\chi=1$，该水平全部固定，$f+1=2+bA(w)$ 在此图既约且不含 $\mathcal L$。若 $\chi=-1$，还需 $w=0$，只能有有限个点。令 $\lambda=1$ 表示直线逐点固定，$\nu=1$ 表示 $\chi=1$，否则相应指标为零。由固定方程及其变换，
$$
         F\sim b^\lambda(f+1)^\nu,\qquad e=\lambda+\nu .
$$
由 $e>0$ 和 G4672 的切向乘子只余
$$
 \begin{array}{c|c|c|c}
     \chi&e&M& F\text{ 的常数倍}\\\hline
     1&2&4& b(f+1)\\
     1&1&3& f+1\\
    -1&1&3& b
 \end{array}
$$
第三行的 $A$ 是偶多项式。它不能用第二行的固定点位置代替。
