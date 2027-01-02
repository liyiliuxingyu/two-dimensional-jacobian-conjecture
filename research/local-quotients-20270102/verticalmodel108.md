# 在极支撑树上显示第一处分裂

## G7268a　记号及局部比例

固定 G7248 的高重根 $c$。沿用 [G7208](../balanced-disks-20270101/assembled107.md) 的曲面 $X$ 和拼合极除子 $\mathcal D$。它的局部极函数为
$$
                  D_c=a_0(x)\prod_j(y-b_j(w))^{m_j/g_0}.
$$
从现在起，在 $x=c$ 的整条底纤维并连同水平极线，将 $\mathcal D$ 的所有重数除以 $b_c$。由 [G7222](../balanced-disks-20270101/integralkernel107.md)，这些新重数都是整数，水平重数为 $n$。归一的局部极函数可取
$$
                   U_c=(x-c)^\alpha
                                  \prod_j(y-b_j)^{N_j}.
$$
它在原函数域中，且 $D_c/U_c^{b_c}$ 是底值处的单位。这里没有在其他底值上做相同除法。

## G7268b　加上一个射影坐标

将首幂 $d$ 写成既约 $p/f$，$p>f>0$。令 $X_0=x-c$，取
$$
                        T=X_0^p y^f .
$$
可在消解清单中加入 $T$ 和 $U_c$。所有 [G7211](../balanced-disks-20270101/verticaldegree107.md) 至 [G7240](../balanced-disks-20270101/regional107.md) 的树和交数公式都可在这张进一步吹起的光滑曲面重算。在分裂盘 $X_0=t^f,\ y=t^{-p}Y$ 上 $T$ 的剩余为 $Y^f$。由 [G7104](../graded-sections-20270101/reciprocal106.md) 与 [G7156](../graded-sections-20270101/onecomponent106.md) 的赋值中心论证，对应一条竖直曲线 $V$，其剩余域恰为 $\mathbb C(Y^f)$。故 $T$ 在 $V$ 上给一次坐标。

在该盘首幂高度为 $E=nd-\alpha$，原局部函数 $U_c$ 的实际极阶为
$$
                  H=fE=np-f\alpha>0 .
$$
所以 $V$ 属于极支撑。这里 $H$ 暂记该顶点的归一极阶，后文涉及全局有限分歧和时将另加下标区分。
