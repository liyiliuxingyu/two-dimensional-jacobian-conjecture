# 系数极化的自交数是公共分母纵次数

## G6386a　直接在一般原线上计算

在仿射源上取 $a_1,\ldots,a_k$ 各既约分母的最小公倍式 $\Delta$，略去非零常数。令 $r=\deg_y\Delta$。由 [G6294](../conjugate-traces-20261231/weightpair96.md) 知 $\deg_y(\Delta a_i)\le r$。多项式
$$
                  \Delta,\ \Delta a_1,\ldots,\Delta a_k
$$
没有公共非常数因子。公共零点至多有限，故在一般 $x=c$ 上无公共零点。$\Delta(c,y)$ 仍有次数 $r$，齐次化后在无穷也没有公共零点。由 G6385 的正规化及线丛次数，
$$
                    \boxed{\quad\mathscr A^2
                =\deg(\mathscr A|_{\mathcal H_c})=r>0 .\quad}
$$
严格正性来自充足。这里已将 $\mathcal Z$ 上的超平面拉回到 $T$，无需再乘一次 $[F:S_0]$。

## G6386b　一般截面和算术亏格

取光滑射影解消 $\pi:Y\to T$，在光滑部分不变，置 $A=\pi^*\mathscr A$。对 $D_\infty$ 的严格变换 $D$ 有 $A\cdot D=1$，对每条例外曲线有 $A\cdot E_i=0$。G6380 给 $A\cdot K_Y=-2$。故曲面上的伴随公式给
$$
                       p_a(A)=1+(A^2+A\cdot K_Y)/2=r/2 .
$$
特别 $r$ 为正偶数。由无基点性和像为曲面，一般超平面拉回为光滑不可约曲线，避开 $T$ 的奇点。其亏格为 $r/2$。G6385 的一般原线只是一族特殊超平面，正规化亏格为零。
