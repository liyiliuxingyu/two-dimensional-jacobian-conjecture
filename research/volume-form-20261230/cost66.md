# 逐列限制权数

## G3947a　底线上的最小阶

令 $F=\sum_{l\ge0} W^l F_l(V)$。在 $L_a$ 一般点，$V-a$ 为局部参数，$T$ 为超越剩余，且 $W=P(V)/T$。故
$$
                e_a=\min_l(k_a l+\operatorname{ord}_a F_l).
$$
相同阶的项带有不同的 $T^{-l}$，不会相消。因此每个非零列都满足
$$
              \deg F_l\ge\sum_a (e_a-k_a l)_+ ,
$$
正部记作 $(x)_+=\max(x,0)$。此处 $e_a$ 不必等于 $\operatorname{ord}_a F_0$，别列可能更小。

## G3947b　把扣除量分给各列

令 $p_i$ 为 G3945 表内各项对应的 $e_a/k_a$，使用与 $d_i$ 同一排序。记 $D_0=D(F)-\sum_a e_a d_a$。对每个非零列，
$$
 \begin{aligned}
        D_0&\ge l w+v\sum_a(e_a-k_a l)_+-\sum_a e_a d_a\\
           &=\sum_{i=1}^M
             \big(d_i(l-p_i)_++(v-d_i)(p_i-l)_+\big).
 \end{aligned}                                               \tag{3947}
$$
故即使已经扣除了所有已知底线贡献，每列仍给一个非负下界。下一章只用达到最高权的最左、最右两列。
