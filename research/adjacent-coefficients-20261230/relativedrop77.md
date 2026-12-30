# 相邻三项的相对间距

## G4808a　无界次数问题

设式 (4768) 在复数上有一列解，具有相邻的最高两项和另外一项，
$$
       B=B_q w^q(1-X/w-Y/w^D),\qquad
       B_qXY\ne0,\qquad 2\le D<q .
$$
本组要证明
$$
                   q\longrightarrow\infty\quad\Longrightarrow\quad
                   D/q\longrightarrow0 .
$$
等价地，对每个固定的 $\varepsilon>0$，满足 $D\ge\varepsilon q$ 的可能次数只剩有限多个。论证不给出最后一个可能次数的可计算上界。

## G4808b　从更强的线性结论进入

若断言不成立，截取 $D/q\to d\in(0,1]$ 的子列。置
$$
  N=2q+1,\quad L=2N-1,\quad J=\lfloor 2/d\rfloor,\quad
        2<R<\min(3,2+d,(J+1)d),\quad M=\lfloor Rq\rfloor .
$$
如此 $Jd\le 2<R$，即使 $2/d$ 为整数也可选 $R$。充分大时 $M-N<D,\ M-N<N-1,\ \lfloor M/D\rfloor=J$。

将证明每个这样的子列上，G4811 定义的必要线性系统最终列满秩。该结论只用递推与一段行约束，毋须先估计 $X,Y$ 的模或辐角。
