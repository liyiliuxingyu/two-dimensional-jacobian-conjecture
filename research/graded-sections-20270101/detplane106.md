# 辅助雅可比的完整因式分解

## G7112a　由所有曲线的阶恢复有理函数

记 $\mathcal Z$ 为边界零组轨道集，$\mathcal T$ 如 G7110，$J$ 如 G7111。则在辅助仿射平面的分式域中
$$
              \boxed{\quad
            J^{-1}=c\,\frac{\prod_{O\in\mathcal Z}H_O(p,q)^{a_O-1}}
                         {\prod_{j\in\mathcal T} L_j(p,q)^{p_j^*}}
                    ,\qquad c\in\mathbb C^\times .\quad}
$$
G7111 确定所有仿射素曲线处的阶，故取商后无任何不可约分子或分母，仿射平面的单位为常数。若有 $a_O=1$，该曲线仍缺失，只是在此系数中不出现。

记 $A_*=Sg_0$。在一般 $P$ 曲线的 $Q=\infty$ 处，$\omega$ 的阶为 $-A_*$，而 $dQ$ 有二阶极。故 $J^{-1}$ 作为 $q$ 的函数在无穷处阶为 $2-A_*$。

## G7112b　与总分歧差核对

由 G7109 比较分子、分母关于 $q$ 的次数，
$$
                  \sum_{O\in\mathcal Z}(a_O-1)b_O
                         =\sum_{j\in\mathcal T}p_j^*+A_*-2.
$$
左侧是 [G7041](../paired-branches-20270101/zeroorbit105.md) 的 $H/g_0$。右侧先给选定长点补回 $A_*$，则每条正中心轨道贡献
$$
             q_O^{\rm long}A_*+
                   {\bf1}_{R>0}\big(1+(RA_*-1)/s\big)
                         =1+(NA_*-1)/s .
$$
这里 $q_O^{\rm long}=\lfloor N/s\rfloor$。故所得恰是 [G7061](../paired-branches-20270101/indexdefects105.md) 在 $\Delta=0,\ z=g_0$ 时的分歧等式。
