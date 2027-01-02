# 在共同底式每个根处比较最低项

## G7579a　先检查可能的共振

设 $a$ 是 [G7578](firstintegral112.md) 中 $H$ 的一个根，记 $s=\operatorname{ord}_a H,\ t=\operatorname{ord}_a W$，并令 $b_a=b$ 当 $a=0$，其余取零。写 $x=p-a$，
$$
                 H=x^s H_1,\qquad W=x^t W_1,\qquad H_1(a)W_1(a)\ne0 .
$$
则 $H W'-m H'W$ 的次数低于 $s+t-1$ 的项均为零，该次的系数为 $(t-ms)H_1(a)W_1(a)$。若 $t=0$，来自 $W'$ 的首项贡献为零，公式仍成立。

若 $t<ms$，由 $ms\le me<\ell$，此系数不为零。若 $t\ge ms$，则已有 $t\ge s(\eta-1)+1$，但在原点还须检查额外的 $b$。

## G7579b　分开较大的 b

由 [G7577](primitivegamma112.md) 还知 $t\le\deg W<em$。当 $t>ms$，差的绝对值仍小于 $\ell$。若 $t\ne ms$，由右边的确切阶数必有
$$
                t=s(\eta-1)+1+b_a .
$$
若 $t=ms$，首系数相消，右边的阶数严格高于 $s+t-1$，即 $sS<1+b_a$。非零根处不可能如此。原点若 $b$ 较大，暂不能排除这一情形。必须利用原点处两个目标各自的消失阶来处理它。
