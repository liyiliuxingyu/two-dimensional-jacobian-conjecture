# 临界根在任意目标坐标下的分裂

## G1706a　独立的局部设置

设 $U,V\in\mathbb C[x][[s]]$，$P=U(0,x),Q=V(0,x)$ 均非常数。此处记变量顺序为 $s,x$。设在轴 $s=0$ 的每一点附近，
$$
       J_{s,x}(U,V)=s^{e-1}\cdot\text{单位},\qquad e\ge2 .
$$
对 $P'$ 的任一根 $\alpha$，在环 $\mathcal O=\mathbb C[[s,x-\alpha]]$ 中置
$$
 \begin{aligned}
 a_\alpha&=\operatorname{ord}_\alpha P',&
 g_\alpha&=\min(a_\alpha,\operatorname{ord}_\alpha Q'),\\
 \Delta_\alpha&=\dim_{\mathbb C}\mathcal O/(U_x,V_x),&
 \mu_\alpha&=(e-1)a_\alpha-\Delta_\alpha .
 \end{aligned}                                                  \tag{1706}
$$
因 $(U_x,V_x)$ 包含 $s^{e-1}$，长度有限。分别在 $U_x$ 和 $V_x$ 上用 $s$ 滤过，或对 $x-\alpha$ 作 Weierstrass 预备，得
$$
            \Delta_\alpha\le(e-1)g_\alpha,\qquad
            \mu_\alpha\ge(e-1)(a_\alpha-g_\alpha) .
$$
特别 $g_\alpha=0$ 时 $\Delta_\alpha=0$。本节 $\mu_\alpha$ 是一个局部长度差，不是奇矩。

## G1706b　允许逐点换目标

在 $g_\alpha>0$ 的点，允许把 $U,V$ 的值平移到零，再作任意形式可逆的目标坐标变换，得一对 $A,B$。此时理想 $(A_x,B_x)=(U_x,V_x)$ 不变，$g_\alpha,\Delta_\alpha$ 也不变。

定义集合 $\mathcal S$ 为这些点中无论怎样选 $A$，均不能使
$$
             A_x=(x-\gamma(s))^{m-1}\cdot\text{单位},
                  \quad\gamma(0)=\alpha,\quad m\ge2            \tag{1706a}
$$
成立的点。若 $A(0,x)$ 在该处恒为常数，也不算满足 (1706a)。单根用形式隐函数定理即满足，故 $\mathcal S$ 上 $g_\alpha\ge2$。这里考察一族根是否始终重合，仅凭 $s=0$ 上的重数不能决定。
