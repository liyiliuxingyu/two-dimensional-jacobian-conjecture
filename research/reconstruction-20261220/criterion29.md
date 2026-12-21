# 二次首坐标的完整线性判据

## G576a　不预设第二坐标的次数

先取任意 $B,F\in\mathbb C[w]$ 和 $U=wQ^2+2BQ+F$，右端 $J$ 为任意 $w,Q$ 多项式。取
$$
 L=Q+B/w,\qquad G=F-B^2/w,\qquad
 J(w,L-B/w)=\sum_{i\ge0}H_i(w)L^i,\qquad
                    \theta=w\,d/dw .
$$
分解 $V=\sum v_i(w)L^i$，次数未指定。对每个正奇数 $j$ 定义
$$
  T_j\Big(\sum h_n w^n\Big)=\sum\frac{h_n}{j-2n}w^n
$$
作用于 Laurent 多项式。自最高非零偶次项向下，对正奇数 $j$ 令
$$
          v_j=T_j(H_{j+1}-(j+2)G'v_{j+2}),                  \tag{576}
$$
高于所需范围的 $v_j$ 和 $H_i$ 都取零。置
$$
 \begin{aligned}
    E&=H_0-G'v_1,\\
    S(w,u)&=\sum_{i\ge0}w^{-i-1}H_{2i+1}(u-G)^i,\qquad
                         N(u)=[w^{-1}]S(w,u) .
 \end{aligned}                                                 \tag{576a}
$$
$u$ 是独立变量。求和与递推均有限。

**判据。** 存在 $V\in\mathbb C[w,Q]$ 使 $U_wV_Q-U_QV_w=J$ 当且仅当 $E=0$ 且 $N=0$。若有解，所有解恰相差 $U$ 的多项式。若 $B(0)\ne0$，仅需检验 $E=0$。

## G576b　证明两条等式的充要性

取坐标 $w,L$ 后行列式不变，算子为
$$
     \mathcal D=(L^2+G')\partial_L-2wL\partial_w .
$$
故 $L^i$ 项正是 $(i-1-2\theta)v_{i-1}+(i+1)G'v_{i+1}$，约定 $v_{-1}=0$。任一非零奇次部分的最高次为某个正奇数 $j$，像的最高次恰是 $j+1$，因为 $j-2\theta$ 可逆。所以 (576) 确已覆盖全部奇次部分。它解出除常数项外的全部偶次要求。最后一项正是 $E=0$。

偶次部分可唯一写作 $W(w,U)$，其中 $W(w,u)$ 是 Laurent 系数的 $u$ 多项式，因为 $U=wL^2+G$。在固定 $u$ 下，$\mathcal D W=-2wL W_w$。把 $L^2=(u-G)/w$ 代入，剩下的方程为 $-2 W_w=S(w,u)$。故 $N=0$ 是所需的充要条件，逐项积分得到 $W$，自由常数为任意 $u$ 多项式。如此构造的 $V$ 在 $\mathbb C[w,w^{-1},Q]$ 中，由 G573b 已是多项式。反向亦同。这也核对了 [G571](../vertical-20261220/residue28.md) 的下标和积分时的符号。
