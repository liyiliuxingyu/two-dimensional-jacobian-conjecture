# 第一段的两列可直接求逆

## G4269a　误差边界

由 G4267，$E_0$ 在原点的阶为 $n+1$。$E_i$ 满足 G4268 的非齐次系统，因 $J_i$ 对应的行列式恒零。对每一层用 $qF(0)\ne0$ 和 $E_i(0)=0$，得到下界
$$
     \operatorname{ord}_t E_i\ge
       \begin{cases}
        n+1&1\le i\le d,\\
        n& d+1\le i<q,\\
        n-1&i=q .
       \end{cases}
$$
在 $i=d+1$ 处，旧误差导数阶至少 $n$，故 $[t^n] E_i=\Lambda w\gamma/(qnb)=-Hw\gamma/n$。因此在 $1\le i\le d$ 要求 $[t^n]J_i=[t^{n-1}]J_i=0$，在 $d+1$ 层则要把前一式换成 $[t^n]J_i-Hw\gamma/n=0$。

## G4269b　两行的行列式

给定 $c_i$ 和此前所有数据，$A_i,B_i$ 在 $J_i$ 中只通过 $(A_i+B_i t)F^{\alpha-1}/L_{n-2}$ 出现。因此系数矩阵为
$$
 \begin{pmatrix}
     b& -2b-\delta Hw/n\\
     -2b&1
 \end{pmatrix},\qquad \delta={\bf1}_{i=d+1}.
$$
行列式为 $bH(1-2\delta w/n)$，末次为 $bH(h+1)/n$，始终非零。若 $\beta=0$，末次求出的 $B_{d+1}$ 还必须为零。若 $q\mid p-i$，可减去 $V^{(p-i)/q}$ 的倍数令 $c_i=0$。
