# 低重修正下仍可消去无穷常数

## G7417a　消去第二个非常数特征的极限

分别记 $U_k\theta/h^3$、$U_+/h^3$ 的极限为 $c_k,c_+$。令
$$
           V=U_k-(c_k/c_0)hU_0,\qquad W=U_+-c_+ h^3 .
$$
由 [G7416](threeorders110.md)，
$$
                  V=O(x),\qquad W=O(x^{D+1}) .
$$
因为乘回的因子分别为 $h^3/\theta,h^3$。在 $a\in J$，$hU_0$ 有单零，故
$$
       \operatorname{ord}_a V\ge
                      \min\{1,1+j_a-\lfloor k d_a\rfloor\}.
$$
$W$ 仍有 [G7415](lowbound110.md) 的阶数下界。两者在每个高重根都与原来的 $U_k,U_+$ 取值相同。

## G7417b　用乘积公式复算

直接有 $\mathcal D_{b+1}(hU_0)=h\mathcal D_b(U_0)=h$，即使 $N$ 有多个根也保留这一公式。因此
$$
             \mathcal D_{b+1}(V)=N a_k-(c_k/c_0)h,\qquad
                     hW'-3HW=N a_{k+1}.
$$
$V$ 的低阶校正与 [G7370](../root-jets-20270102/lowexception109.md) 一致。区别在于这里只证明了 $V$ 的无穷增长至多一次，尚未证明它是一次以下多项式。
