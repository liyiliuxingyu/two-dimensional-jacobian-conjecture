# 单后继时一次提取的分母

## G3033a　把局部指数写成既约式

对 G3031 的情形，$\lambda\nu=n/(fh)$，其分母恰为 $f$。已知 $b_>(\nu)\mid\lambda$，而 $\Phi=f\lambda$。有
$$
    \operatorname{lcm}(\lambda,\operatorname{den}\nu)=\Phi,
                   \qquad B_A=B_{A_1},\quad Z_N=0.             \tag{3033}
$$
后两项同 G3029。若 $B_A=\lambda$，唯一的正后继直接终止于一图。若 $B_A<\lambda$，则此后继也不能立即终止。这由 $\Phi_1=\lambda$ 与 G3026 得到。

## G3033b　不需要先假定 $s=1$

在整串 $L=0,\ v=1$ 的节点上，每一次都将入圈公共因数 $\Phi$ 除以 $f$。故每一节点对 $B_A\gamma_A$ 的新增项为
$$
                  (\Phi-\Phi_1)(d-1)/2,
$$
对 $B_A N_A$ 的新增项为 $(\Phi-\Phi_1)d$。此处 $d=q_0/\lambda$ 是该节点的数，沿路径未必恒定。事实上进入本节点时 $J/\Phi=sd$，离开时 $J_1/\Phi_1=(1+f(s-1))d$，差为 $(f-1)(s-1)d$。所以沿这种路径，入圈的局部次数单调不减，严格增加恰在 $s>1$ 的步骤。这种节点一直没有负方向，仍须由 G3004 或后续一般分裂处理它的末端。
