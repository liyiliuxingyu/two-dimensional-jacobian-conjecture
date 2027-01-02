# 清分母以后整行都非正

## G4491a　固定曲线的等式决定两行

设 $B=-1,\ A=-s,\ s\ge1$。G4488 的本原方向可取 $(-1,s,0)$，故
$$
         v=f^s/a,\qquad L_\delta=f^s-\delta a,\qquad
                     L_\delta'/L_\delta=-\delta a'/f^s .
$$
最后一式先用 $v'=D/v,\ \delta^2=D$，再恢复分母 $a'$。如果只用 $-\delta/v$，就会漏掉 $a'/a$。

设 $F$ 有 $b$ 个不同的不可约因子，其中 $1\le b\le2$。G4488 给 $F$ 正是相应的 $L_\delta$ 之积乘常数。从 $\mathcal J=F/F'$ 和 $v'=D/v$ 得
$$
          E=e/b,\quad N\varepsilon_a=s\varepsilon_f-E,\qquad
                      sN\varepsilon_f=\varepsilon_a-E .
$$
特别地 $E$ 是正整数向量，且 $s\mid E_f$。所以 $E_f\ge s$，$M$ 中 $a$ 的一行
$$
                        (-E_a,\ s-E_f,\ -E_g)
$$
逐项非正。这里需要全部固定曲线的约化方程，不能只用 $F\mid1+\mathcal J$。

## G4491b　第三条曲线上 a 不能在有限处取零

平面内 $a$ 与 $g$ 的零集不交。在 $C_g$ 的平面外缺点 $o\in B_j$，[G4375](../coordinate-support-20261230/order72.md) 给
$$
                  \operatorname{ord}_o(a|_{C_g})=M_{aj}d_o/R_j\le0 .
$$
故 $a$ 作为 $\bar C_g$ 上的有理函数，其所有零点只能在 $\bar C_g\setminus C_g$ 的唯一一点。$a$ 在此曲线上不是常数，否则 $g$ 与 $a$ 的一次平移相伴，违反指数不共线。
