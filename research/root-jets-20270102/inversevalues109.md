# 反演各项在根上的固定倍数

## G7349a　用形式留数反演

记 $P_j=p_j/m$，其中 $m=9v$，$P_0=1,\ P_1=0$。本段 $P_j$ 只指归一化幂和。设 $\operatorname{res}_t$ 取 $dt$ 前 $t^{-1}$ 的系数。对于首项为 $t$ 的变换 $Z(t)$，形式留数不变。对 $Z^n dZ$ 逐项验证即可，$n\ne-1$ 时为导数，$n=-1$ 时 $Z'/Z$ 的首项是 $t^{-1}$。因此 $j\ge2$ 时
$$
 \begin{aligned}
 a_j&=\operatorname{res}_Z t(Z) Z^{j-2}dZ\\
    &=-\frac1{j-1}\operatorname{res}_t Z(t)^{j-1}dt .
 \end{aligned}
$$
第二式先对 $t Z^{j-1}$ 求全微分。没有固定普通复变量的收敛分支。

## G7349b　两个根值的代入

在 $h$ 的一个根 $c$，首一式专化为 $(t-\lambda_c)^{8v}(t+8\lambda_c)^v$。于是 $Z^{j-1}$ 在该处为
$$
             (t-\lambda_c)^{j-1}
             \left(1+\frac{9\lambda_c}{t-\lambda_c}\right)^{(j-1)/9}.
$$
可改用 $t-\lambda_c$ 取形式留数，故
$$
         a_j(c)=\alpha_j\lambda_c^j,\qquad
         \alpha_j=-\frac{9^j}{j-1}\binom{(j-1)/9}{j}.
$$
这只用了两组根在零阶的重数，故该式不依赖次数参数 $a_0$。当 $(j-1)/9$ 为正整数时倍数为零，不能对任意 $j$ 除以它。
