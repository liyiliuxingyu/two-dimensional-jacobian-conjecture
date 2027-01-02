# 在原曲面上直接删去所有轴

## G5318a　重定全局记号

取 [G5035](../ramification-traces-20261230/manyaxes80.md) 的有限正规曲面覆盖 $\pi:S_0\to\mathbb A^2$，全局次数记 $M$。轴 $D_a$ 互不相交，均为仿射直线，轴外是局部同构。像为互异的本原多项式曲线 $\Gamma_i$，每一像对应的轴集记 $A_i$。$D_a$ 到像正规化为多项式 $P_a$，次数 $f_a$，横截次数 $e_a$。允许 $e_a=1$。设
$$
       S_i=\sum_{a\in A_i}e_af_a,\quad F_i=\sum_{a\in A_i}f_a,\quad
       \omega_i=S_i-F_i,\quad l_i=M-S_i .
$$
在原曲面上取约化曲线
$$
               Z_i=\pi^*\Gamma_i-\sum_{a\in A_i} e_aD_a .
$$
右边按 Weil 除子写，剩余分量都在一般点无分歧，取其约化闭子概形。记 $\delta(Z_i)$ 与 $\delta(\Gamma_i)$ 为各自在全部仿射点的正规化余长之和。空曲线取零。

## G5318b　图与旧曲线

沿 $\Gamma_i$ 的本原参数取图并保留普通部分，得到 [G5098](../outer-cycles-20261230/globaldisc81.md) 的环 $R_i$，记其正规化余长为 $\delta_i$。图有限且双有理地映到 $Z_i$，因为加入的参数整且在一般点唯一。故
$$
      \delta(Z_i)-\delta_i=\dim_{\mathbb C}
                           (R_i/\mathbb C[Z_i]).
$$
两侧都是仿射曲线。局部比较可在完备环中作，因为有限模的完备化正合，有限余长不变，图上不同参数点的完备环分开成积。以下在单个源点用 $D$ 表示下方局部次数，与 $M$ 区分。
