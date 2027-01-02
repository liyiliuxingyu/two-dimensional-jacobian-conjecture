# 低重根处的极阶只需计算一个相邻项

## G7444a　去掉第二个极阶预算

记 $\epsilon_a=\lfloor2d_a\rfloor$，$e_a=\lfloor k d_a\rfloor-j_a$。把 [G7443](exactatlow110.md) 用于 [G7419](rootratio110.md) 的平方误差，得到
$$
          \operatorname{pole}_a E\le
              M'_a=\max\{0,\,2e_a-2+\epsilon_a\}.
$$
比 [G7420](polecost110.md) 少了 $2f_a-2$ 一项。具体地，若 $e_a=0$ 则不计极点，若 $e_a=1$ 仅在 $d_a\ge1/2$ 时计一次。若 $e_a\ge2$，只需计 $2(e_a-1)$ 再加 $\epsilon_a$。

由 [G7421](cubicspecial110.md)，除 $R=T=1$ 外必须满足
$$
             R\le2D+2+\sum_{a\in J}M'_a,\qquad
             (k-2)D+T\le2+\sum_{a\in J}M'_a .
$$
这里即使 $2D+2=0$ 也照常使用清分母后的次数界。

## G7444b　小极阶时的截断

若全部 $e_a\le1$，则 $\sum M'_a\le |J|\le T$。因此 $k\ge5$ 时 $D\le0$。若全部 $M'_a=0$，因 $T\ge1$，从 $k=4$ 起就有 $D\le0$，且 $D=0$ 时 $R=T\le2$。例外 $R=T=1$ 本身满足这些弱界。

若存在 $e_a\ge2$，不能把 $M'_a$ 统一压到一。最大的中心极指数只约束某些根，其他中心仍可能在较小的尺度上分开。
