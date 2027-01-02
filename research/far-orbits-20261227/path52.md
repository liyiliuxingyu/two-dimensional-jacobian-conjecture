# 无共同整除条件的路径定理

## G2400a　完成下降

在 G2399b 选择的子方向 $j$ 上有 $t_j=t_v l$。若素数 $s\mid l$，则 $s\nmid k$，所以对下方每条轴，
$$
            \operatorname{ord}_s d_i
                  \ge\operatorname{ord}_s(lu)
                  \ge\operatorname{ord}_s(l B_v).
$$
若 $s\mid t_v$ 但不整除 $l$，沿用 (2399) 已有的界。因此 (2399) 的后两项在子节点成立。特别 $lB_v\mid M_j$，而由 (2398)
$$
                            p_j=l u+k M_j .
$$
故第一项也成立。树有限，必能到达一条末线。若开始只有一叶，直接使用起点条件。

## G2400b　得到的上下界

在每个 G2397 的实际局部组中，无需 [G2290](../mixed-traces-20261227/orbitinput51.md) 的共同整除假设，至少存在一条轴 $i$ 满足
$$
    \boxed{\qquad
         \frac{\gcd_j(f_j d_j)}{d_c}\ \bigg|\ t_i\
           \bigg|\ \frac{d_i}{\gcd(d_i,d_c)} .
                       \qquad}                               \tag{2400}
$$
右侧整除正是 (2399) 最后一条逐素数条件，左侧对每条轴成立。因 $p\mid d_c,\ d_i=p k_i$，特别有 $t_i\mid k_i$。还可从任何已满足 (2399) 的节点开始，在其下方找到这样一条末线。

若所有 $d_i\mid B$，则 $d_i/\gcd(d_i,d_c)\mid B/d_c$，故这条轴恰有 $t_i=B/d_c$，并恢复 G2293 的最短轨道公式。一般情形只断言至少有一条轴落入 (2400) 的范围，不能把上界逐轴应用。
