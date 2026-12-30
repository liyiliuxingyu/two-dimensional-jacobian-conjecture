# 对称解消去两个平移系数

## G4065a　不能积分的一次项

将 G4064 的 $E$ 代入
$$
           \operatorname{Jac}(V,E)=
              2A\big(F_0'v-Q e'+(v-Qv')A^2\big).
$$
由 G4063 第二式，
$$
           v-Q v'=2QB,\qquad F_0'v-Qe'=2QB^3-4g_3 B+4\delta .
$$
对每个多项式 $v$，$v-Qv'$ 的 $Q$ 一次项必为零。因此第一式的 $2g_1 Q$ 必消失，即 $g_1=0$。在第二式令 $Q=0$，用 $v(0)=0$ 和 $B=Q$，得到 $\delta=0$。

## G4065b　反对称解的三个系数

对 $D=A d+u Q A^3$，计算
$$
  \operatorname{Jac}(V,D)=
     F_0'd+\big(d-2Qd'+3uQ F_0'\big)A^2+uQ A^4 .
$$
与 G4063 第一式比较 $A^4,A^2,A^0$，得到 $u=1$ 以及
$$
\begin{aligned}
               d-2Qd' &=6Q^3-4g_3-3Q F_0',\\
                     F_0'd&=Q^5-4g_3 Q^2+16\alpha .
\end{aligned}
$$
第一式在每个单项式上的乘子是 $1-2j$，没有整数零点。这和对称解中的 $1-j$ 有本质差别。
