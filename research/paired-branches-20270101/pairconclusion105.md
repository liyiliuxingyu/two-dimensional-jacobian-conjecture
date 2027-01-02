# 阶至少五时的短边推进

## G7023a　合并各分离面

在 [G6847](../rotating-centers-20270101/nextrotation102.md) 的假设下，由 [G6994](../conjugate-differences-20270101/rotationplusfour104.md) 已知 $B\ge2e+4$，等号要求 $e$ 奇。若 $e\ge5$ 且等号成立，选择任一 $H$ 的有限极点，[G6997](../conjugate-differences-20270101/firstfour104.md) 和 [G6998](../conjugate-differences-20270101/doublefour104.md) 给出三种分离面，双重行还须分 $b=1,2$。[G7002](../conjugate-differences-20270101/uniquefour104.md) 至 [G7003](../conjugate-differences-20270101/firstbreakfour104.md) 给出它们共用的图与中心断点。

两条简单轨道由 [G7004](../conjugate-differences-20270101/twosimple104.md) 排除。大中心的单条简单轨道由 G7017 排除。双重行在 $b=2$ 时由 [G7005](../conjugate-differences-20270101/doubledfull104.md) 排除，在 $b=1$ 时由 G7018 至 G7022 排除。故在不可逆假设下
$$
                          e\ge5\ \Longrightarrow\ B\ge2e+5 .
$$
结合偶数阶，只有 $e=3,\ B=10$ 需要另查。若 $5\mid e$，新下界还可再加一。

## G7023b　为何阶三尚未覆盖

G7022 的多项式插值仅要求 $e>1$。但 G7018 在组织全部根时用到了唯一底值以及中心剩余根恰占四个归一单位。阶三时中心重数四可能降为一，中心值正则的其他高重根也尚未排除。若先使用唯一底值，换底所得目标可能没有恒定的纵首系数。若先使用中心重数四，则可能误记中心幂和的精度。因此须从更早的局部约束开始。
