# 分歧上界的逐支等式

## G1964a　总和中的两个长度

在 G1963 的每条正规化支上令 $\nu_i=\operatorname{ord}_{s_i}$，取 $\nu_i(0)=+\infty$。则
$$
 \boxed{\quad\sum_i\nu_i(J)=
             \sum_i(k_i-1)+2\delta+\tau .\quad}                \tag{1964}
$$
事实上 $\ell_A(R^\vee/JR^\vee)$ 是乘 $J$ 的行列式的 $t$ 阶。在 $\widetilde R$ 上算同一行列式，单位的范数为单位，$s_i$ 在第 $i$ 个因子的范数为 $\pm t$，总阶为左端。在 $JR^\vee=I'\subset R\subset R^\vee$ 之间逐段计算长度，G1963b 给右端。特别即便所有选支单独均光滑，它们的并也可能贡献正的 $\delta$。

## G1964b　各支上的导子和接触

用 $\epsilon_i$ 表示 $L$ 中只取第 $i$ 个坐标的幂等元，令
$$
 \begin{aligned}
 O_i&=\mathbb C[[s_i]],&
 c_i&=\min\{d\in\mathbb Z:\epsilon_i s_i^d O_i\subset R\},\\
 a_i&=\min_{b\in I'}\nu_i(b),&
 J_i&=\nu_i(J).
 \end{aligned}
$$
导子指数 $c_i$ 非负有限，因为 $R\subset\widetilde R$ 且包含 $t$ 的某个幂乘 $\widetilde R$。由迹对偶的双反性，
$$
 \epsilon_i s_i^d O_i\subset R\quad\Longleftrightarrow\quad
        \operatorname{pr}_i R^\vee\subset s_i^{1-k_i-d}O_i .
$$
故 $\operatorname{pr}_i R^\vee$ 的最低阶正好为 $1-k_i-c_i$。再由 (1963) 得
$$
            \boxed{\quad J_i=k_i-1+c_i+a_i .\quad}             \tag{1964a}
$$
若有删支，则 $I'$ 落在极大理想内，各 $a_i\ge1$。若有其他选支，则 $\epsilon_i\notin R$，因为 $R$ 局部，各 $c_i\ge1$。若只有一条选支，$c_i=0$ 等价于 $R=O_i$。因此在本章的局部曲面条件下，G348 的逐支等号恰好要求整条局部纤维积为光滑约化单支。这里允许到底参数仍有分歧。
