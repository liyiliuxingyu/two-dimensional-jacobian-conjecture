# 缩小之后的周期和带符号阶数

## G7169a　两种最小分母

在一个中心轨道 $O$ 记 $r=|O|$，$N=N_i$，令 $l$ 为 $r\theta$ 的最小正分母。先前以 $s$ 表示 $r\rho$ 的分母。对原零组，$l=s$ 且 $l\mid N$，由 [G7040](../paired-branches-20270101/zerowidth105.md)、[G7060](../paired-branches-20270101/sharpergcd105.md)。原正组写
$$
      Z=z_O/g_0,\quad f=\gcd(N,Z),\quad
                         b=(Sg_0N-1)/s.
$$
由 [G7042](../paired-branches-20270101/positiveperiod105.md)，$b$ 为正整数且 $(b,N)=1$。所以
$$
             r\theta=r+bZ/N,\qquad l=N/f,\qquad N/l=f .
$$
因此每条轨道的 $l$ 都整除 $N$，不要求 $\theta$ 本身为整数。

## G7169b　缩小组不是原有限值补轴

令 $\varepsilon_c$ 在有限底值取一、无穷取负一。定义带符号整数
$$
                          e'_O=rl(\varepsilon_c-\theta).
$$
原零组上它就是 [G7041](../paired-branches-20270101/zeroorbit105.md) 的 $a_O\ge1$。原正组均在有限底值，故
$$
                   e'_O=-bZ/f<0,\qquad
               (e'_O-1)N/l=-bZ-f .
$$
负值不能解释成原目标的局部映射次数。它是以新尺度计算微分时的阶数平移。以下将把所有这些带符号量先求和，再与原来的有限分歧和比较。
