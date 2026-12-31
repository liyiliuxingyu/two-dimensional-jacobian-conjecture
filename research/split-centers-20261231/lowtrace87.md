# 提取一整段负次系数

## G5569a　固定四个投影

取 $u=1/b,\ w_0=b^2-cb^4$，记 $A\sim A_0w^{2j},\ B\sim\beta w^z,\ a=A_0\beta^2$。按 [G5078](../ramification-traces-20261230/evensimpletrace80.md) 取
$$
       T_0=(G(w_0)/a)^{1/N},\quad T=(V^\circ/a)^{1/N},\quad
                   \lambda_0=-2A_0\beta/(Na).
$$
二者均以 $w_0$ 开头。取 $1\le k\le z$。对正则函数 $w^k$ 求和，所得为 $b$ 的多项式，依 [G4986](../shift-relations-20261230/compstatement79.md)。沿 [G5017](../ramification-traces-20261230/filteragain80.md) 分成四个部分 $u^i L_i(w_0),\ 0\le i\le3$，每个 $L_i$ 都必须是多项式，且 $w_0\mid L_2,L_3$。

## G5569b　所需精度

只读出第 $i=1,2,3$ 部分中 $u^i w_0^{k-z}$ 的系数，忽略 $b$ 次数至多 $4(k-z)-4$ 的项。四个投影不增次数，$u^i w_0^{k-z}$ 的次数为 $4(k-z)-i$。若某一部分没有更高项，这三处系数都须为零。第一部分在 $k=z$ 时还须先知 $L_3=0$，这时才可用 $w_0\mid L_1$。下文主要使用第二和第三部分。

由 $T=T_0+2u\lambda_0 w_0^{1-z}+O(b^{-4z-1})$，任何次数至多 $k$ 的整数 Laurent 级数 $Q(T)$ 在这一精度下除第零部分外只有
$$
                 2u k\lambda_0 [T^k]Q\cdot w_0^{k-z}.
$$
