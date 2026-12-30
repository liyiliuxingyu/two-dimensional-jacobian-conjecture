# 不含外侧解时的三个近支

## G5078a　近支迹的两个奇系数

假设一个分量不含外侧解。置 $u=1/b,\ T_0=(G(w_0)/a)^{1/N}\sim w_0,\ \lambda_0=-2A_0\beta/(Na)$。因 $D=AB$ 次数为 $N-z$，与 [G4992](../shift-relations-20261230/traceone79.md) 同样的反解给
$$
 \begin{aligned}
       T &=T_0+2u\lambda_0 w_0^{1-z}+O(u^{4z+1}),\\
       w_r&=w_0+2u\lambda_0 w_0^{1-z}(1-y_r)+O(u^{4z+1}).
 \end{aligned}
$$
这里中心的三个近支由 $X=2uy_r$ 表示。G5068 取 $\omega=1$ 时，[G4991](../shift-relations-20261230/closechanges79.md) 仍给
$$
    y_r=r+\gamma_r u^2+O(u^3),\quad
         r^3+2r^2+3r+4=0,\quad \gamma_r=(r^2+5r+4)/(12c).
$$

## G5078b　其余支的精度

在 G5064 的非中心处，将归一化余项的目标值从 $\Psi(T)$ 换回 $U^\circ$，扰动为
$$
        \eta=(U^\circ-\Psi(T))/T^\rho=O(b^{-20z-5}).
$$
单根反解给每条 $w=T A_\alpha(1/T)+O(T\eta)$，$A_\alpha(0)=\alpha$。将 $T$ 换成 $T_0$，除偶幂外只剩 $2u\lambda_0 w_0^{1-z}\alpha$ 至所需精度。有界支在 $1/T$ 上从常数开始，导数为 $O(T^{-2})$，扰动为 $O(b^{3-20s})$，故不贡献这两个奇幂。

迹为多项式。依次比较 $u^{4z-3},u^{4z-1}$，如 [G4993](../shift-relations-20261230/oneclosegroup79.md)，所含近支的 $\gamma_r$ 之和为零。因此或全取三个，或全不取。
