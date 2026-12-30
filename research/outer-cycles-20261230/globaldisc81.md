# 多轴上的精确判别式因子

## G5098a　普通部分的全局环

取 [G5035](../ramification-traces-20261230/manyaxes80.md) 的数据，沿 $\phi_i$ 换底，在全部一般普通片上取坐标环的像 $R_i$。这是 $\mathbb C[t]$ 上的有限无挠模，故自由。记其整基迹判别式为 $D_i$，空块取一。对每个落在本身参数芽上的源轴点，用 G5089 的 $\lambda_{e_a-1}$。置
$$
  \Lambda_i(t)=\prod_{a\in A_i}\prod_{v\in D_a}
                 (t-P_a(v))^{\lambda_{e_a-1}(v)} .
$$
光滑像芽上 $k=1$ 且 $j=1$，由 [G1967](../slice-differences-20261226/transversal48.md) 可直接得 $\lambda=0$。未分歧轴也取零。因此积有限。用 $C_i,H_a,\omega_i$ 及 $\gamma_j$ 如 [G5037](../ramification-traces-20261230/discsquare80.md)。

## G5098b　逐点比较而无需开平方

记相差非零复常数为 $\doteq$。则
$$
   \boxed{D_i\Lambda_i^2\doteq
      C_i^{\omega_i}\prod_{a\in A_i} H_a
                    \prod_{j\ne i}(\gamma_j\circ\phi_i)^{\omega_j}.}
$$
在自身像芽上用 G5097。异芽处没有轴块需要删去，直接把 G5095 的曲面判别式拉回到另一个参数盘，贡献 $k(e_a-1)$ 乘真实交数。轴外是局部同构。各点按 [G5036](../ramification-traces-20261230/paritycurve80.md) 求和，这次每项都按整数计。局部化和完备化保持投影的像，这也可把 $R_i$ 写成原代数除去普通投影的核，再用平坦性验证。左右两式在有限点的阶相同即得结论。
