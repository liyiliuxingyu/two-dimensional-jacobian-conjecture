# 对低次目标选用未平移的末端图

## G4192a　目标表达式

取 [G3881](../double-model-20261230/sreg65.md) 的原始二次模型，尚未将 $Q$ 减去用于首项计算的 $R(W)$。写
$$
 \begin{gathered}
    f=WQ^2-\beta Q,\quad S=QD(f),\quad V=f-C(W),\\
                \deg C=q,\quad \deg D=a .
 \end{gathered}
$$
这里的 $C$ 是该章的 $P_1$。按 G4128，$\beta,D(0)$ 不同时为零。[G623](../discriminant-20261220/moves30.md) 的变换只将 $D$ 的根一起平移或保持不动。交换只在 $a=1$ 时出现，故 $D$ 的根重数表始终与 $D_0$ 一致。

## G4192b　两块的分工

有限 $W,Q$ 组成平面开集。在 $W\ne0$ 时可由 $WQ$ 还原 $Q$。在 $W=0$，若 $\beta\ne0$，可在 $WQ-\beta\ne0$ 借 $Q=f/(WQ-\beta)$ 还原。若 $\beta=0$，用 $D(0)\ne0$ 和 $Q=S/D(f)$ 还原。

余下的点都在 [G3883](../double-model-20261230/snormal65.md) 的乘积方程图中，满足
$$
                   uS=D(f),\qquad W=fu^2+\beta u,\qquad u=0 .
$$
此时 $f$ 是 $D$ 的根。反之这些点不属于上述平面开集，因 $\beta\ne0$ 时 $WQ=\beta$，而 $\beta=0$ 时 $f\ne0$。分块可以防止在两张图的重叠部分重复计数。
