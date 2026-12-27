# 沿两个方向计算相同的导数

## G1703a　一般形式的引理

设 $U,V\in\mathbb C[x][[s]]$，记 $P=U(x,0),\ Q=V(x,0)$，$P$ 非常数。设 $U_s(x,0)=H(x)\not\equiv0$，且
$$
             J_{x,s}(U,V)\in s^{e-1}\mathbb C[x][[s]],
                     \qquad e\ge2 .
$$
在 $\mathbb C(x)[[s]]$ 中定义
$$
             \partial=(U_s)^{-1}\partial_s,\qquad
             \nabla=\partial_x-U_x\partial .
$$
它们分别是固定 $x$ 对 $U$ 求导、固定 $U$ 对 $x$ 求导。直接用商法则得到 $[\nabla,\partial]=0$。也可在局部参数 $U-P$ 上验算，两算子在 $x,U$ 上的交换子均为零，且 $H$ 在系数域内可逆。又
$$
                  \nabla V=-J_{x,s}(U,V)/U_s .
$$
每取一次 $\partial$，$s$ 阶至多下降一。故 $\nabla\partial^{j-1}V$ 在 $s=0$ 为零，$1\le j\le e-1$。

## G1703b　同时约束分母

置 $R_0=Q,\ R_j=R_{j-1}'/P'$。令 $s=0$，前述等式给
$$
         R_j=(\partial^j V)(x,0),\qquad 1\le j\le e-1 .       \tag{1703}
$$
对任何变量 $z$，把 $D_z=U_z^{-1}\partial_z$ 反复作用于 $V$，第 $j$ 次的分母至多为 $U_z^{2j-1}$。确实前一次分子 $A_j$ 递推为
$$
          A_{j+1}=U_z(A_j)_z-(2j-1)U_{zz}A_j ,
                       \qquad A_1=V_z .
$$
分别用 $z=x$ 在轴上算、用 $z=s$ 算完再取轴值得
$$
              \gcd(P',H)^{2j-1}R_j\in\mathbb C[x].
                                                               \tag{1703a}
$$
即使 $H$ 有零点，(1703) 仍为有理函数恒等式，无需在这些点实际做光滑换元。
