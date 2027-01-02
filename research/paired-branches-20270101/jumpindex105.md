# 与行列式中的周期项逐轨抵消

## G7059a　一个逐轨恒等式

将 G7058 的三项分别求和，
$$
 \begin{aligned}
        2 C_O[K]
          &=K(Kd+1)z/s-\big(Kd-T_O(K)\big)+K(d-g_O)\\
          &=K^2dz/s+K(z/s-g_O)+T_O(K).
 \end{aligned}
$$
注意 $r_O m_O E_O=dz/s$。所以全部正轨道中二次项的总和为 $K^2 L$。记
$$
               J_O=(Sd-1)z/s,\qquad
                     J=\sum_O J_O,\qquad G_*=\sum_O g_O ,
$$
均为正整数，求和从此只取正轨道。每个 $J_O$ 只按中心共轭轨道计一次。

## G7059b　得到一个不含分母的差

对照 G7043，二次项和所有 $T_O(K)$ 逐项抵消，得到
$$
               2\left(\sum_O C_O[K]-\chi_K\right)
                              =K\big(H-J-G_*\big).
$$
代 G7057b，便有
$$
              H\ \ge\ J+G_*-\frac{2e[K]}{K}
                       \ \ge\ J+G_*-2g .
$$
这个手写必要条件对任意普通矩形适用，不要求 $B\le3S$。它控制有限分歧和，并非 [G6979](../conjugate-differences-20270101/triplerange104.md) 的无范围版本，后者给一次序下的亏格上界，方向不同。以下将保留本式丢弃的非负余量。
