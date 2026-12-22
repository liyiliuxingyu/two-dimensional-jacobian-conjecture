# 有一个投影的临界根始终重合

## G1707a　把局部递推用于更换后的坐标

若 $g_\alpha>0$ 且 $\alpha\notin\mathcal S$，取满足 (1706a) 的 $A$。积分后有 $A=f(s)+w^m$，其中 $w=(x-\gamma(s))$ 乘一个单位；取根使等式精确成立。将 $f(0)$ 移到零。此时
$$
                f' B_w-mw^{m-1} B_s=s^{e-1}K,\quad K(0,0)\ne0 .
$$
故 $\lambda=\operatorname{ord}_s f$ 在一到 $e$ 之间。为完整起见复查 [G982a](../lines-20261221/collision36.md)。令 $b_j=[w^{mj+i}]B$，固定 $1\le i<m$，$b_{-1}=0$，则
$$
          (mj+i)f'b_j-m b_{j-1}'=s^{e-1}[w^{mj+i-1}]K .
$$
对于 $i=1$，$b_0$ 的阶恰为 $e-\lambda$。只要前一次阶 $e-j\lambda>0$，求导后阶严格小于 $e-1$，下一次的阶恰为 $e-(j+1)\lambda$。因所有系数正则，必有 $\lambda\mid e$。其余 $i$ 按同一递推得到相应下界，直至下界为零。

## G1707b　长度与首个非整幂

所以 $B(0,w)$ 中第一个指数不被 $m$ 整除的项恰在
$$
              m(e/\lambda-1)+1 .
$$
因 $g_\alpha>0$，$\lambda=e$ 不可能。故 $A(0,w)=w^m$，$B(0,w)$ 无常数项且次数至少从 $m$ 起，得到 $m=g_\alpha+1$。再由 $A_w=mw^{m-1}$，$B_w(s,0)$ 的阶为 $e-\lambda$，有
$$
 \begin{aligned}
 \Delta_\alpha&=g_\alpha(e-\lambda),\\
 \mu_\alpha&=(e-1)(a_\alpha-g_\alpha)+g_\alpha(\lambda-1).
 \end{aligned}                                                  \tag{1707}
$$
第一式也可在 $\mathbb C[[s]][w]/(w^{m-1})$ 上看乘 $B_w$ 的三角矩阵。对角元相同且非零，余核长度即行列式的阶。
