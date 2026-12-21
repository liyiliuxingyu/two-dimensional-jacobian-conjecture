# 极轴上真分裂的严格整数界

## G463a　零根处还要除以旋转阶

取 [G446](../layers-20261220/pole24.md) 的任一真分裂。记当前根数和极阶的归一数为 $m,J>0$，当前宽度 $j/f$，其中 $j,f$ 互素。记
$$
 \begin{gathered}
       W=fJ-jm>0,\quad
       H=z^{\mu_0}\prod_{i=1}^b(z^f-b_i)^{\mu_i},\qquad
       m=\mu_0+f\sum_{i=1}^b\mu_i,\\
       J_0=J-j\sum_{i=1}^b\mu_i,\qquad
       f J_0=W+j\mu_0,\qquad J_i=W+j\mu_i .
 \end{gathered}
$$
真分裂要求 $H$ 至少有两个不同根，故 $b\ge1$。由 [G450](../layers-20261220/actual24.md) 有
$$
              F'+\frac jW\frac{H'}H F=1,\qquad
                    F(\epsilon z)=\epsilon F(z)
                        \quad(\epsilon^f=1)
$$
的有理特解。第二式使用 $(j,f)=1$。也可在所有旋转解上平均而得。$F$ 至少有一个有限极点，理由是若 $F$ 为多项式则必在所有 $H$ 根处为零，而无穷处的比较只允许一次。极点都在 $H$ 的根上。

若该极点属于第 $i$ 个非零轨道，其阶为 $j\mu_i/W$，给出
$$
                 1\le W\le j\mu_i\le jm/f<J .
$$
若在零点有极阶 $h>0$，则 $h=j\mu_0/W$，并且 $f\mid h+1$。故
$$
                \boxed{\qquad W\mid J_0,\qquad
                          1\le W\le J_0<J .\qquad}             \tag{463}
$$
此处的整除只在零点为极点时使用。只由 $W\mid j\mu_0$ 推不出它。等价地看 G451a 中 $A$ 在 $X=0$ 上的值非零，或直接令 $J_0=W(h+1)/f$ 即得。

## G463b　任意真分裂满足的条件

两种极点位置给出
$$
   \boxed{\qquad
        0<W=fJ-jm<J,\quad f=\left\lfloor jm/J\right\rfloor+1,
                                      \quad J\nmid jm .\qquad} \tag{463a}
$$
也可用 $W\mid J_0$ 或者至少一处 $W\mid j\mu_i$ 作额外检验。特别当 $J\mid m$ 时，真分裂不可能发生。沿不分裂的直段只会有当前分母内的共同平移，$J$ 和 $m$ 不变。因此有
$$
 \boxed{\quad J\mid m\quad\Longleftrightarrow\quad
       \text{只有一个末组轨道、没有更晚的真分裂且末端 }e=1 .
             \quad}                                          \tag{463b}
$$
这里右边的无真分裂条件不能遗漏，因为一个真分裂也可能只有一个后继轨道。确实不再分裂时由 G446c 有 $m=G f_C K,\ J=e f_C K$，且 $(e,G)=1$。整除迫使 $e=1$。此时开根图在原点局部可逆，不能有非平凡的旋转固定该点，故 $G=1$，且 $J=m$。反过来这些等式立即给整除。

## G463c　对整张矩形的应用

初始取 $m=B,\ J=\Delta=(A-B)/d$，对任意选定的循环商，首系数可以有多个不同根。若 $\Delta\mid B$，则 $B=\Delta$，只有一条极轴且 $e=1$。无分歧图没有正次的低幂，稳定子就是整个旋转群，故 $R=1$。由 [G367](../orbits-20261220/each21.md) 在固定次数比下能严格下降。于是最小矩形满足
$$
                       \boxed{\qquad \Delta\nmid B .\qquad}   \tag{463c}
$$
即使不取最小，取平凡商 $d=1$ 时原极轴指数至少二，故有 $A-B\nmid B$。若 $\Delta\mid B$ 的下降情形确实发生，$d$ 必大于一。这也可由后一句验证。

与 [G432d](../packets-20261220/primitive23.md) 比较，本章对初始状态没有使用零端无分歧，也没有使用 $[y^{pB}]U$ 独根。对零端自身的正宽度节点，极阶公式和方程符号都不同，不能直接在那里照搬 (463a)。
