# 不再限制单个标号的权

## G5008a　重新核算混合系数

从 [G5006](../shift-relations-20261230/auditpoints79.md) 的第一个问题开始。给定有限标号集 $I$，各 $a_i>0$，只要求 $\sum a_i\le1/2$。允许某个 $a_i>1/4$。在 $x_i^2=0$ 的交换代数中记
$$
 \begin{gathered}
  X_i=(1-a_i)e^{a_i u},\quad Y_i=X_i-1,\qquad
  \mathbb E f=\int_0^\infty f(u)e^{-u}\,du,\\
  m_J=\mathbb E\prod_{i\in J}Y_i,\qquad
  S_*=\sqrt{\mathbb E(1-\sum_i x_i X_i)^4},\quad [\varnothing]S_*=1.
 \end{gathered}
$$
$[I]$ 提取全体标号之积的系数。若 $n=|I|\ge3$，置 $B_n=12(n-3)!$。本组将给出
$$
   \frac7{256}\sum_{|T|=3}m_T
       \le-\frac{[I]S_*}{B_n}
       \le\frac43\sum_{|T|=3}m_T .
$$
这加强了 [G4949](../shift-relations-20261230/induction79.md) 中的 $1/128$。只要总和满足要求，不同标号可以有相等的权。

## G5008b　先重数有序与无序配对

设 $A=1-\sum x_i,\ Y=\sum x_iY_i,\ V=\mathbb E Y^2,\ W=\mathbb E Y^3,\ U_4=\mathbb E Y^4$。对四元集 $Q$，$[Q]U_4$ 为 $24m_Q$。在 $[Q]V^2$ 中每个无序配对 $J,K$ 贡献 $2\cdot2!\cdot2!\,m_Jm_K$，共有三个配对。故
$$
    [Q] (U_4-9V^2)=24H_Q,\qquad
        H_Q=m_Q-3\!\sum_{\{J,K\}}m_J m_K.
$$
不论有多少权相等，三个配对都要计入。
