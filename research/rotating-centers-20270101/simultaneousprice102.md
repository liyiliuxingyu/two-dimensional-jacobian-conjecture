# 多张图同时要求的首项消失阶

## G6777a　以极阶为尺度观察所有中心

固定一处 $\beta$ 的极点 $c$，设 $s=x-c$，阶为 $t$。取在全部 $e$ 张图正则的多项式 $F(x,y)$，纵次数 $n>0$。置 $Y=s^t(y-\beta)$。令 $-k$ 为 $F$ 写成 $Y$ 多项式后各系数最小的 $s$ 阶，记
$$
                   F=s^{-k}(P(Y)+O(s)),\qquad P\ne0 .
$$
若 $k>0$，在每张图上 $Y=\gamma_i(s)+s^t y_i$，$\gamma_i(0)$ 是 $e$ 个不同非零常数。由 $y_i^j$ 系数正则知 $tj<k$ 时 $P^{(j)}(\gamma_i(0))=0$。因此 $e\lceil k/t\rceil\le n$。连同 $k\le0$ 的情形，恒有 $k\le t\lfloor n/e\rfloor$。

## G6777b　应用到两个目标

原首系数满足
$$
         \operatorname{ord}_c([y^n]F)\ge t(n-\lfloor n/e\rfloor).
$$
写 $\operatorname{ord}_c([y^{pB}]U)=p A_c$，$V$ 对应为 $q A_c$，由两首项的幂成比例。对 $M=qB\equiv1\bmod e$ 使用该式，得
$$
                A_c\ge t\left((1-1/e)B+1/(eq)\right)> B .
$$
故每个有限极点均来自严格高重根。特别 $A\ge\sum_i A_{c_i}$，给出所有中心极阶总和的上界。这一检验只用各图分别正则，没有把整条目标曲线的次数都算给某一张图。
