# 用一组留数记录不可消去的参数

## G2842a　定义与不变性

对 $\epsilon_j=1$ 的每个指标，置
$$
              I_j=[t^j]\operatorname{res}
                          (G F^{-r_j/N} F_w).                 \tag{2842}
$$
只有有限个这样的指标。沿 G2841b 的流，写 $\delta$ 为对 $\xi$ 求导。当前 $F,G$ 的变化为
$$
   \delta F=t^i((PF+\Theta F)u+F_w v),\qquad
   \delta G=t^i((QG+\Theta G)u+G_w v).
$$
对 (2842) 微分，将含 $\partial_w\delta F$ 的项分部积分，得到
$$
 \begin{aligned}
    \delta I_j
       &=[t^j]\operatorname{res}
                    F^{-r_j/N}(F_w\delta G-G_w\delta F)\\
       &=-\chi[t^{j-i}]\operatorname{res} F^{-r_j/N}u=0 .
 \end{aligned}
$$
确实若 $j\ge i$，被取留数的系数次数至多 $-r_j+c_{j-i}+c_i<-1$。$i>j$ 时直接为零。

## G2842b　不依赖如何分解变换

每个正合变换可逐层分成 G2841b 的流。首个非零层 $i$ 由保持二形式给出 $(E-i)u+v'=0$，若 $i=E$，正合性使该层的 $v$ 为零，因差形式的留数为 $-v$。用相反的流消去这一层，下一步仍正合。逐层无限复合在任一固定层只有有限次有效操作。故 (2842) 在整个正合群下都不变。
