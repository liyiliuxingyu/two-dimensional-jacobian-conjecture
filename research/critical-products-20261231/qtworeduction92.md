# 约简低次数为二时的不同问题

## G5994a　先按本原性降到奇次数

现在取本原参数 $X(u),Y(u)$，次数 $2d,md$，$m\ge3$ 为奇数，$d>1$。假设坐标环中有次数二的 $t$。由 [G5876](../cubic-minors-20261231/leastdegree90.md) 和 [G5877](../cubic-minors-20261231/baseverify90.md)，$d$ 亦奇，$X=R(t)$，第二近似根在平移高坐标、仿射变换低坐标以后给出
$$
             Y^2=Q(R)-S,\qquad
          \deg Q=m,\ \deg R=d,\ \deg S=e,\qquad
             e\mid d,\quad r=d/e\ge3 .
$$
这里为后面方便，$S$ 的符号与 G5976 相反。仍有 $\mathbb C[R,S]=\mathbb C[t]$。取 $t=u^2+\alpha$，$Y^2$ 是偶多项式且 $Y$ 次数奇，故 $Y=u D(t)$。于是
$$
                  Q(R(t))-S(t)=(t-\alpha)D(t)^2 .
$$

## G5994b　反向条件也可检验

若有这样的 $Q,R,S,\alpha,D$ 及环生成等式，置 $X=R(u^2+\alpha),Y=uD(u^2+\alpha)$。则 $S(t)=Q(X)-Y^2$ 属于参数环，所以 $t$ 亦属于参数环。$D$ 非零，故 $u=Y/D(t)$ 在函数域内，参数本原。两坐标的次数也正确。

不同于 [G5536](../separated-heights-20261231/degree2test86.md)，此处 $Q$ 尚未归一为切比雪夫多项式，$S$ 也允许非线性。只有取得所需条件以后才能使用该处的分类。
