# 偶数下降中的最高次项

## G4137a　先给一个可重复的计算

在 $G=0$ 时，令 $y_s=Y_{2s}$。直到需要的某个 $s$ 为止，假设
$$
        R_{2s}=\lambda_0\binom ws b^{-s}t^{n-s}
                       +\text{次数低于 }n-s\text{ 的项}.
$$
取 $n-1-s\ge0$ 且 $p-2s\ge0$。记 $L=[t^{n-1}]Y_0$，故 $\lambda_0=bhL$。则
$$
         \deg y_s\le n-1-s,\qquad
         [t^{n-1-s}]y_s=L\binom ws b^{-s}.
$$
允许右边为零。

## G4137b　归纳中的乘子

在第 $s$ 步有
$$
                 H_{p-2s}y_s+L_{p-2s+2}y_{s-1}=R_{2s}.
$$
$L_{p-2s+2}$ 不增次数。$H$ 对 $t^{n-1-s}$ 的最高乘子是 $b(h+s)$，对以上各次也不为零，故得到上界。令 $A_s=[t^{n-1-s}]y_s$，取 $t^{n-s}$ 系数得
$$
         b(h+s) A_s-(w-s+1)A_{s-1}
                     =bh L\binom ws b^{-s}.
$$
用 $(w-s+1)\binom{w}{s-1}=s\binom ws$，给出所述系数。稍后从第四次下降出现的附加项，必须先证其纵次数低于 $n-s$。
