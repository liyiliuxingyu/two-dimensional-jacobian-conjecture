# 每个普通分量都含外侧支

## G5598a　合并所有参数

在 [G5248](../branch-moments-20261231/slopes83.md) 的真实偶次模型及 [G5124](../outer-cycles-20261230/outergoal81.md) 所记普通部分 $\mathcal D$ 中，只保留模型自身的假设，得到
$$
                 \boxed{\ \text{每个普通分量都至少含一条外侧支。}\ }
$$
设有违反者，按 G5590，在每个中心都能整簇取迹。若 $z\le j-2$，用 [G5566](../separated-heights-20261231/narrowresult86.md)。若 $z\ge j-1$，用 G5592 至 G5594 确定有界支和同尺度支数，再用 G5595 至 G5597 排除。根数的推导中同时用到 $w^k$ 和 $w^k X$，后者始终取 $k\ge1$。这是一条手写证明候选。

## G5598b　分量数的直接上界

由 [G5065](../ramification-traces-20261230/outerscale80.md)，所有外侧支分为
$$
                   h_\infty=\gcd(t,4N)=\gcd(t,8s)
$$
个循环，各循环在同一普通分量内。故 $\mathcal D$ 的分量数至多 $h_\infty$。这一步未对 $\gcd(t,s)$ 加限制。若为单中心，[G5301](../branch-moments-20261231/onecenter83.md) 另有排除分取的论证。

[WideDegrees.lean](WideDegrees.lean) 核对最小次数的常数余式、宽区间误差与次数、边界及最小参数的代数消元，见[依赖输出](widedegreeslean.log)。从原曲面的迹到指定的稀疏因子仍须另行复核。
