# 统一的标号计数

## G4947a　线性部分的系数

设 $n=|I|\ge3$。下文对二、三、四元集分别用 $J,T,Q$ 作下标。对 $b\ge1$，
$$
                  [K]A^{-b}=|K|!\binom{|K|+b-1}{b-1} .
$$
因为在 $Z^{|K|}$ 中，标号的每种排列贡献一。另有 $[J]V=2m_J,\ [T]W=6m_T,\ [Q]U_4=24m_Q$。$[Q]V^2$ 中每个无序配对有两种顺序，故
$$
                  [Q] (U_4-9V^2)=24 H_Q .
$$
以 $B_n=12(n-3)!$ 归一化，从 G4946 得
$$
                [I]L/B_n=\sum_{T\subseteq I}m_T,\qquad
                [I]C/B_n=\sum_{Q\subseteq I}H_Q .
$$
以后对 $J,T,Q$ 的求和均按上述固定大小。标号不够时相应和为零。

## G4947b　用主项代入两种算子

代入 $L$ 得 $J(L)=6VW/A^3,\ Q(L)=2W^2/A^4$。因此
$$
 \begin{aligned}
   [I]J(L)/B_n&=3\sum_{T\subseteq I}m_T
                                \sum_{J\subseteq I\setminus T}m_J,\\
   [I]Q(L)/B_n&=\sum_{T\subseteq I}m_T
                                \sum_{T'\subseteq I\setminus T}m_{T'} .
 \end{aligned}
$$
第二式按有序三元集对求和，没有再除以二。两个余集分别给 $(n-3)!/2!$ 与 $(n-3)!/3!$，恰与 $6\cdot2\cdot6$ 及 $2\cdot6^2$ 的因子配合。
