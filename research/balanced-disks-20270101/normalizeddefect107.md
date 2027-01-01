# 分歧差的整除性

## G7172a　第一层即得整性

G7171 的 $\gamma_c(k)$ 是底域上的格基行列式极指数，因而为整数。取 $k=1$，有 $1-\delta\in\mathbb Z$。由 [G7061](../paired-branches-20270101/indexdefects105.md) 的非负性得
$$
        \boxed{\quad \delta=\frac{H-J-G_*+2g_0}{2g_0}
                  =\frac{\Delta}{g_0}\in\mathbb Z_{\ge0} .\quad}
$$
这是对所有普通矩形的必要条件，不要求先有任何一支有理辅助铅笔。等价地，$H\equiv J+G_*\pmod{2g_0}$。

## G7172b　代回已知的等号排除

若纵首系数 $a(x)$ 有至少三个不同根，[G7164](../graded-sections-20270101/everyroot106.md) 已排除 $\Delta=0$。若至少三条正轨道各满足 $\gcd(m_O/g_0,z_O/g_0)=1$，则 [G7161](../graded-sections-20270101/twoprimitive106.md) 同样排除等号。因此满足任一条就有
$$
                              H\ge J+G_* .
$$
与 [G7061](../paired-branches-20270101/indexdefects105.md) 的普通下界相比提高 $2g_0$。当 $g_0=1$ 时等于提高二，$g_0>1$ 时保留完整的整除增量。

这些应用依赖前卷排除相应等号的手写几何推导。整除式只依赖局部格和全局求和，下面再给不用行列式的奇偶核对。
