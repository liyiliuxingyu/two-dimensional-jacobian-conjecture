# 图线的分母有几个不同零点

## G4624a　固定两条支撑

回到 [G4528](../punctured-graphs-20261230/startgraph74.md) 的几何假设，沿用单分歧短截面、中间层、一根且非一次等限制。开平面为 $\mathcal U$，$C_i=\iota B_i$，仅 $C_g,C_f$ 遇平面，方程分别记为 $g,f$。每条 $C_i$ 是仿射直线，$O_i=C_i\setminus\mathcal U$ 称为有限缺点集，另有唯一星点 $P_i^*=\bar C_i\setminus C_i$。有限缺点在 $B_g,B_f$ 上，见 [G4373](../coordinate-support-20261230/open72.md)。不假定曲面在这些点光滑。

在任意一组平面多项式坐标 $A,B$ 中假设
$$
           g=D(A)B+P(A),\qquad 0\ne D\in\mathbb C[A],
                    \qquad \gcd(D,P)=1 .
$$
互素性也由不可约性得到。设 $D$ 有 $k$ 个不同零点。$k=0$ 时用 [G4406](../coordinate-support-20261230/twosupport72.md)，$k=1$ 时用 [G4582](../punctured-graphs-20261230/graphcomplete74.md)。下面只处理 $k\ge2$，不限制 $f$ 的次数。

## G4624b　参数直线上的点

在 $g=0$ 上，$A$ 给同构到去掉 $D$ 的零点的仿射直线，其逆由 $B=-P/D$ 给出。光滑完备化因此用 $A$ 作射影坐标。$D$ 的 $k$ 个零点与 $\infty$ 恰是 $O_g$ 加星点，故 $|O_g|=k$。其中至少 $k-1$ 个有限缺点对应 $D$ 的零点。

下文 $z=g,\ v=f$，$M$ 按 $g,f$ 排行列。常数缩放只改变非零常因子。所用 $p,Q,d,H$ 均为本组内部次数。
