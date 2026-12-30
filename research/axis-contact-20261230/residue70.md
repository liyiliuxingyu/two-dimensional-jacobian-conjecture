# 留数是否自动消失

## G4263a　常数项为零

若 $\beta=0$，写 $J=\sum J_j(W) Q^j$。G4262b 中的 $W$ 原函数存在当且仅当
$$
          \sum_{j\ge0}[W^j]\big(J_{2j+1}(W)(v+C(W))^j\big)=0
                     \quad\text{在 }\mathbb C[v]\text{ 内}.
$$
这正是令 $W^{-1}$ 的系数为零，已除去非零常数。若 $C(W)-C(0)$ 的阶为 $s+1$，取 $(v+C(0))^k$ 系数且 $k<s$，只有 $j=k$ 能贡献。因为 $j>k$ 时 $(s+1)(j-k)>j$。由此恢复全部 G4259a 的缺项。

## G4263b　常数项非零

若 $\beta\ne0$，对 $A_e=0$ 得到的 $U_o$，使用 [G833](../six-20261221/primitive34.md) 中有限分支的论证。取形式解
$$
    V(W,Q(W,v))=v,\qquad Q(0,v)=-(v+C(0))/\beta .
$$
存在唯一性由 $V_Q(0,Q)=-\beta$ 保证。在此分支上
$$
        \frac{J_e-J}{2WZ}
           =-\frac{J}{V_Q}
                  -\frac d{dW}U_o\big(W,Z(W,v)\big).
$$
第一项关于 $W$ 正则，第二项为 Laurent 级数的导数，均无留数。左端是 $\mathbb C[W,W^{-1},v]$ 中的元素，故 $W^{-1}$ 系数作为 $v$ 的多项式恒为零。这一情形没有额外留数条件。
