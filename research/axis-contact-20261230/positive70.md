# 将方向条件移到目标的首系数

## G4235a　用一次平移恢复正系数

记 $z=1+c^2$。这是 $V|_R$ 在轴参数 $Y$ 下的首系数。对 $n\ge0$ 定义
$$
               F_n(z)=\sum_{j=0}^n
                   \frac{(A)_j(B)_{n-j}}{j!(n-j)!}z^j .
$$
比较形式级数有
$$
 \begin{aligned}
    \sum_{n\ge0}F_n(z)T^n
       &=(1-zT)^{-A}(1-T)^{-B}\\
       &=\sum_{l\ge0}\frac{(A)_l}{l!}(z-1)^l
                                   T^l(1-T)^{-A-B-l}.
 \end{aligned}
$$
右式的 $T^r$ 系数是 G4234 最后一式左边乘 $(A+B)_r/r!$。因此所求约束为 $F_r(z)=0$。所有系数严格为正，故 $z\notin\mathbb R_{\ge0}$，特别 $c$ 不能为实数。

## G4235b　三项递推

对生成函数关于 $T$ 求导，再乘 $(1-zT)(1-T)$，比较 $T^j$ 系数，得到
$$
 \begin{aligned}
       (j+1)F_{j+1}
       &=\big((j+A)z+j+B\big)F_j\\
       &\hspace{6mm}-(j+A+B-1)zF_{j-1},
 \end{aligned}
$$
其中 $F_{-1}=0,\ F_0=1$。使用 $F_r=0$，这给出一个长度 $r$ 的三对角系统。它同时保留两个端点，适合控制非实根的模。
