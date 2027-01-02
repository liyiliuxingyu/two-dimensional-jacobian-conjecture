# 一张三值有理函数同时记录正负方向

## G6251a　取目标所需的幂

[G3016](../local-fibres-20261227/nodederivative56.md) 给出
$$
            \Psi=\lim_{\varepsilon\to0}
                \varepsilon^{j_0}(\Omega-D_i)
                         =\zeta^{j_0}F_N(t).
$$
由于 $j_0 e=n(ez)$，G6250 保留的一批上
$$
                     R(t)=(\Psi/c)^e
$$
是 $t$ 的有理函数，且正是目标 $w$ 的极限。用的是目标分母增长 $e$，可能大于 [G3035](../local-fibres-20261227/signedode56.md) 的节点局部分母。无穷时 $\Psi$ 的值来自下一项的非零系数，故 $R(\infty)=1$。

## G6251b　逐个局部次数

在 $0,\alpha_1,\ldots,\alpha_v$，[G3017](../local-fibres-20261227/nodeorders56.md) 给 $\Psi$ 的带符号阶为 $-J_r/\Phi_r$，$t$ 的局部次数为 $W_0/\Phi_r$。于是
$$
     \operatorname{ord}_{t_r}R=-J_r/(bz),\qquad
        \deg R=P_* /(bz),\qquad
          \operatorname{ord}_\infty(R-1)=s .
$$
最后一式用 $(J/\Phi)/(W_0/\Phi)=s$。若 $L=0$，零位置的阶为 $e/f$，保留为零点。其余零点都是 $e$ 重，共 $s-v$ 个，因总零极阶相等。其余位置没有临界点，由 [G3016](../local-fibres-20261227/nodederivative56.md) 的微分式及 $t$ 在其余位置无分歧得到。因此在一上方只有无穷可能分歧，$s=1$ 时也保留此点作为指定点。
