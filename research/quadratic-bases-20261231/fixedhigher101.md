# 固定临界值时的循环基变换

## G6738a　先在开根底上取得一张平面

令 $A=b$，$\rho^a=C$，$Y=\rho(w-\beta)$。置 $z=b+Y^a$，$M=aY^{a-1}u$。则
$$
                dM\wedge dY=du\wedge dz=\rho^{-1}dY\wedge dT .
$$
在 $\mathcal E=\mathbb C(T,\rho)$ 上，固定 $Y$ 求导给 $M_T=-1/\rho$。与 G6711 相同，取一般常数 $Y_*$ 并令 $H=M(T,Y_*)$，得
$$
                    M=H(T)+G(Y),\qquad G\in\mathbb C(Y).
$$
此处 $G$ 未必只依赖 $Y^a$。利用 $U,V\in\mathcal E[Y]\cap\mathbb C(Y)[H]$ 和 $H$ 非常数，照 G6711b 在每个有限 $Y$ 处消极，即得 $U,V\in\mathbb C[Y,H]$ 且 $dU\wedge dV=dH\wedge dY$。

## G6738b　若根不下降就有仿射不动点

若 $\rho$ 有非平凡共轭 $\eta\rho$，让换片固定 $T,w$。则 $Y\mapsto\eta Y$，$M\mapsto\eta^{-1}M$。由于
$$
           H^\sigma-\eta^{-1}H=\eta^{-1}G(Y)-G(\eta Y),
$$
两边属于 $\mathcal E\cap\mathbb C(Y)=\mathbb C$，记为 $\gamma$。于是 $U,V$ 在整张平面上的仿射变换 $(Y,H)\mapsto(\eta Y,\eta^{-1}H+\gamma)$ 下不变。此变换有固定点，与面积非零矛盾。故 $\rho\in\mathbb C[T]$，$H\in\mathbb C(T)$。
