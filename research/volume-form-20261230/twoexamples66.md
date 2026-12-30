# 局部方程允许第二个值

## G3966a　检验分母中的幂次

取 $s=2,\ \ell=r=2,\ m_0=2$，令
$$
  T_1=\frac{1}{\xi^2-1},\quad
  P_H=\xi^2-1,\quad A=-\frac{(\xi^2-1)^3}{\xi},
                  \qquad H_0(t)=t^6(t+1).
$$
可验 $A^2=1/(T_1^5(1+T_1))$，$P_H H_0(T_1)A^s=1$，$rP_H=A T_1'$。此处 $\beta=0,\gamma=-1,\ u=0,\ v_0=1$，且 $D_\beta=6$，恰有 $(D_\beta-s)r=s(s+2)$。所以微分方程、开根扩张、清分母及最高次数界本身容许第二个值。

## G3966b　可复算部分

[otherend66.py](otherend66.py) 以精确分式核对五组首项。另对 $1\le s,\ell\le64$、$1\le m_0\le s$ 枚举 (3963) 的整阶条件，$a=0$ 有 6935 组，另允许 $a\ne0$ 且 $v_0\ge1,d_\gamma\ge0$ 的有 3162 组，见[输出](otherend.log)。未穷举 $r$，未构造全局对合。

[OtherEnd.lean](OtherEnd.lean) 有八条局部命题，包括确定底值、高重根、导数阶以及其余零点总数界，见[输出](otherendlean.log)。G3960 的导子传递、G3961 的函数域生成和 G3962 的循环群作用仍为手写步骤。
