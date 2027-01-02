# 对数导数的二阶方程

## G6024a　两个根的对称式

令 $H_1,H_2$ 为 G6023 二次方程的两根，$l_i=M(q-H_i)/(w(M-H_i))$。置
$$
\begin{aligned}
 D&=(1-w)((2q-1)^2-w),\\
 E&=M(M-1)(1-w)-Q,\qquad J=w E,\\
 B&=M\big(2E+(q-M)(2M-1)(1-w)\big).
\end{aligned}
$$
由和与积直接得到
$$
       l_1+l_2=B/J,\quad l_1 l_2=-M^2 Q/J,\quad
        (l_1-l_2)^2=M^2(q-M)^2D/J^2 .
$$
故差的对数导数为 $T=D'/(2D)-J'/J$。若 $S=B/J$，则 $l_i'=T l_i+(S'-TS)/2$。

## G6024b　消去一个根

由平方的二次关系再加上导数，有
$$
     l_i'+l_i^2=(S+T) l_i+(S'-TS)/2+M^2 Q/J .
$$
所以 G6023 的 $g$ 满足 $\mathcal L(g)=0$，其中
$$
\begin{aligned}
   \mathcal L(g)&=A_2g''-A_1g'-A_0g,\\
   A_2&=JD,\\
   A_1&=(B-J')D+JD'/2,\\
   A_0&=B'D/2-BD'/4+M^2 QD .
\end{aligned}
$$
三系数是次数至多四、三、二的多项式，且 $w\mid A_2$。同一个方程在无穷处的两支也适用。
