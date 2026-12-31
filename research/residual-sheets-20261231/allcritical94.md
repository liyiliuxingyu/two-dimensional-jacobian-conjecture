# 任意真轴在早截断上的交数下界

## G6143a　单行保留所有相邻轴

合并 G6140 至 G6142，
$$
    \boxed{\quad e_i C_i^2+
              \sum_{l\ne i}(e_l-1)C_l\cdot C_i
                        \ge -L h_i,\qquad
                     h_i=1+N_i(\lambda-1).\quad}
$$
因为 $V_\partial\cdot C_i=0$。此处 $h_i$ 与 [G423](../packets-20261220/matrix23.md) 中只按像投影次数计的数不同。若所有高度已分开且有完备幂图，$e_i C_i^2/L$ 在 [G382](../ramification-20261220/axes22.md) 记号下为
$$
       -f_i(1+n_i(\lambda-1))+\Delta_i/e_i
                    =-h_i+\sum_{P\in C_i^{\rm aff}}(1-1/j_P) ,
$$
核对了常数项和不等号。这里用的是有限处修正，换底一般零点不增加这一项。

## G6143b　按相交图加总

取任一非空指标组 $J$，要求其中轴在 $Y$ 上都不遇组外真轴。令 $R_J=\sum_{i\in J}(e_i-1) C_i$。将单行分别乘 $(e_i-1)^2/e_i$ 后相加，得
$$
 \begin{aligned}
 R_J^2\ \ge{}&-L\sum_{i\in J}(e_i-1)^2h_i/e_i\\
     &+\sum_{\substack{i<l\\i,l\in J}}
        (e_i-1)(e_l-1)(1/e_i+1/e_l)\, C_i\cdot C_l .
 \end{aligned}
$$
第二行非负。若随便删去相遇的真轴，第一行不等式左边的混合交数是正号，不能保证仍可删除。
