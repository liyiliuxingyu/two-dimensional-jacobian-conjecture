# 每个非零 Smith 指数的上下界

## G2028a　来自目标重数的下界

将 $M_U$ 在 $H$ 上用单位行列变换提出 $\mu-b_U$ 阶单位阵。剩余方阵的每项都在 $(x,y)$ 中，沿第 $i$ 个目标支至少有 $r_i$ 阶。因此每个正的有限 Smith 指数至少为 $r_i$。不能将自由的零对角元计入。

## G2028b　导子消去全部挠元

取 $A_U$ 的有限组 $B$ 生成元。它们生成 $C$ 模 $R_U$，相应的满射 $\pi:C^b\to R_U$ 在各离散赋值环上都可取线性截面 $s$，因为各块自由。若 $a\in\mathfrak c$，则
$$
        A_U\longrightarrow B^b,\qquad u\longmapsto a s(u)
$$
有意义，因 $a C\subset B$。与原生成元映射复合正是乘 $a$。这说明在 $A_U$ 上乘 $a$ 经过一个自由 $B$ 模。张量 $C$ 后，所有挠元进入自由模时都变为零，所以 $\mathfrak c$ 消去 $\operatorname{tors}N_U$。

因而每一支的正有限指数都至多为 $c_i$。结合 G2027，
$$
 \boxed{\quad \sum_i r_i(b_U-d_{U,i})
                \ \le I-\tau\le\
                 \sum_i c_i(b_U-d_{U,i}).\quad}               \tag{2028}
$$
两侧都可将 $U$ 换为 $V$。特别在单支目标重数为二、导子为二的普通尖点，两侧相等。$I-\tau$ 不再需要做任何级数提升，直接等于 $2(b_U-d_U)=2(b_V-d_V)$。其他二重支应保留上界中的导子指数。
