# 通过缩放短变量算出积分常数

## G6679a　固定首根作微分

保持 G6678 且 $l=\deg h>0$。置 $\rho(z)=v+h(z)$，把第一变量 $\widehat v$ 换成 $\tau\rho(z)$，$\tau$ 为新的独立变量。记新目标为 $P_\tau,Q_\tau$，$Y^N=P_\tau,\ Y\sim\lambda_\tau z$。其中
$$
       \lambda_\tau^N=c(\tau h_l)^{n_0},\qquad
         \theta=n_0/N\in(0,1),\qquad
           \tau\partial_\tau\lambda_\tau=\theta\lambda_\tau .
$$
隐式求导并利用原雅可比行列式得
$$
         \left.\partial_\tau Q_\tau\right|_Y
             =-\frac{J_0\rho}{\partial_z P_\tau}
             =-\frac{J_0\rho\,\partial_Y z}{NY^{N-1}} .
$$
这里 $\partial_z P_\tau$ 包含 $\tau h'(z)$ 的链式项。交叉相乘后它在行列式中消去。

## G6679b　常系数变成一个低阶截断

令 $F(\tau)=-N\lambda_\tau [Y]\,(P_\tau Q_\tau)/J_0$。微分并用上式得
$$
             \tau F'=\theta F+\tau S,\qquad
             S=\lambda_\tau [Y^0]\,\rho(z)\partial_Y z .
$$
用形式留数换元，
$$
       S=[z^0]\,\rho(z)
                  \left(\frac{P_\tau}{\lambda_\tau^N z^N}\right)^{-1/N}.
$$
确实左式取 $Y^{-1}dY$ 的系数，换成 $\lambda_\tau\rho(z)\,dz/Y$ 即右式。由于 $\rho$ 是 $l$ 次多项式，只需括号在 $z^{-1}$ 展开到第 $l$ 项。
