# 沿极大分块链找出唯一的一层

## G2640a　从小块到大块

令 $\Gamma=\langle H,T\rangle$。在 $\Gamma$ 的不变等价关系之间取一条不能再插入的链，从单点划分 $\mathcal P_0$ 到单块划分 $\mathcal P_s$。令
$$
              R_j=\ker(H\to\operatorname{Sym}(\mathcal P_j)).
$$
它们在 $\Gamma$ 中正规，从一增至 $H$。取首个 $\pi(R_j)\ne1$ 的 $j$，则 $\pi(R_j)\supseteq A_n$。以下令 $B$ 为 $R_j$ 的导列稳定项，$B$ 完美且在 $\Gamma$ 中正规，$\pi(B)=A_n$。最后一点因 $A_n$ 完美且 $[S_n,S_n]=A_n$。

## G2640b　各大块的直接子块

写 $u=|\mathcal P_j|$，每个 $Y\in\mathcal P_j$ 内的直接子块数为 $v=|\mathcal P_{j-1}|/u$。由 $T$ 整轮换，$T$ 在大块上为 $u$ 轮换，在小块上为 $uv$ 轮换，故 $T^u$ 在 $Y$ 内是 $v$ 轮换。

$\Gamma_Y$ 在 $Y$ 内这些小块上诱导的群 $D_Y$ 本原，否则可将中间划分由 $\Gamma$ 的作用搬到其余各大块，得到更长的不变链。$B$ 逐个保持各大块，它在 $Y$ 的小块上诱导的群是 $D_Y$ 的完美正规子群。记该作用核为 $K_Y\le B$。所有 $K_Y$ 之交为 $B\cap R_{j-1}$，故包含于 $\ker\pi$。
