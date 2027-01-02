# 在复数上只作频率计算

## G6934a　子空间的逐坐标描述

记
$$
                    e_k=(\zeta^{ik})_{0\le i<N}.
$$
按 $k$ 模 $N$ 取一组代表。这是 $\mathbb C^N$ 的一组基。复化的 $V_d$ 恰由 $N/d\mid k$ 的 $e_k$ 张成，因为这些向量都是 $d$ 周期且数目为 $d$。令
$$
        \mathcal T=\{s>1:\ \exists\,F=A(T),\quad
           A,T\in K[Y],\ \deg T=s\}.
$$
由 G6930b，
$$
        P_{\mathbb C}
             =\operatorname{span}\{e_k:\exists\,s\in\mathcal T,\ s\mid k\}.
$$
包含 $s=N$，所以 $e_0$ 始终在其中。

## G6934b　即使周期本身不被保持

对任意 $r>1$ 整除 $N$，
$$
          V_{N/r}\subseteq P
             \quad\Longleftrightarrow\quad
               \exists\,s\in\mathcal T,\quad s\mid r .
$$
必要性只看 $e_r$，充分性看所有 $r$ 的倍频。两边原空间都在有理数上定义，复化后的包含可按有理矩阵秩降回有理数。因此若 $r$ 是素数，该包含迫使存在次数恰为 $r$ 的右因子。合数时暂只能保证一个非平凡因数。
