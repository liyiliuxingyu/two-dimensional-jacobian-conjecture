# 从原行列式再算四条微分式

## G5731a　取根及符号

沿 [G5627](../split-centers-20261231/quartergrid87.md) 置 $g=\gcd(s,2t)$，$t=8gv$，$h=t/2$，$d=s-h=ga$，$E=4v+a$，$\mu=4d$，$M=16d$。设 $Q=(F/F_t)^{1/t}\sim w$，$L=\sqrt A B_0$，$\xi=\sqrt A(X-B_0)$，$U=\sum b_i\xi^i$。对 $\xi$ 固定作 $F$ 导数，记为点。原行列式是 $V_wU_X-V_XU_w$，变换给
$$
       F'\sqrt A\,(U_\xi-2\xi\dot U)=wX^4-4X^2+16c .
$$
因为 $X=(\xi+L)/\sqrt A$，同时含 $A^{5/2}$ 的分母在右边四次项，符号与 [G5652](../outer-parity-20261231/newcoordinates88.md) 一致。

## G5731b　消去一项系数

记 $\Lambda=w/(F'A^{5/2})$。逐次比较得
$$
 \begin{aligned}
  b_1&=\Lambda(L^4-4AL^2/w+16cA^2/w),\\
  \dot b_0&=b_2-2\Lambda(L^3-2AL/w),\\
  \dot b_1&=3b_3/2-\Lambda(3L^2-2A/w),\\
  \dot b_2&=-2\Lambda L,\qquad \dot b_3=-\Lambda/2.
 \end{aligned}
$$
由于 $L^2=AB_0^2$，第一行括号除以 $L^4$ 为 $1+O(Q^{-2z-1})$。用首项反解 $\Lambda$ 的相对误差相同。在无穷 Laurent 域中进行，不涉及 $F'$ 的有限零点。
