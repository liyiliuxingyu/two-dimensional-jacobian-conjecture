# 手写条件与形式化的接缝

## G3558a　用整数重新表述

[ContactBudget.lean](./ContactBudget.lean) 的最后一条定理以整数 $p,q,m,G,R,h,L,a,t$ 为变量，其中 $G=\delta+\beta p,\ a=\alpha,\ t=wq$。分别输入 G3553 的 $m\ge(a+L)p$，由 $D\ge H,\ D\ge Hw$ 得到的两个上界，以及 G3554 的
$$
                         \min(m,ap+t)\le(h+2)G .
$$
当 $a=0,\ 0<h<R$，输入 G3555b 的两个去分母结论
$$
   hp\le H(m-Lp),\qquad LR(2h+1)p\le (h+1)Hm .
$$
当 $a=h=0,\ t=q$，输入 G3557a 的两种选择。其余比较和分支的合并已由 Lean 检查。输出是
$$
                     p+q+t\le2m-ap+G ,
$$
即 (3554a)。这里没有形式化轴分解和对数微分本身。

## G3558b　若漏掉接触项

[contact61.py](./contact61.py) 枚举 $400817$ 组满足所列数值筛选的参数。一个算术例子为
$$
 \begin{gathered}
 R=2,\quad h=0,\quad L=1,\quad \alpha=1,\quad \beta=0,\\
 D=2,\quad w=1,\quad p=24,\quad q=36,\quad m=49 .
 \end{gathered}
$$
此时 $\epsilon=60$，故 $2m-\epsilon=38$，仍小于 $p+q-2=58$。但 $\delta\ge25$，故 (3554) 已不可能。这个例子只用于区分两个次数估计的力度，未要求其余几何条件可实现。脚本中的有限选值范围也不承担一般性证明。
