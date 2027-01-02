# 一条支撑只能有一个低于阈值的根轨道

## G4377a　加权的根差和

按 [G4299](../quartic-support-20261230/normalcontact71.md) 将 $u$ 平移为 $b$。对各 $p_s$ 在 $x=\infty$ 上的 Puiseux 根分别编号为 $b_{s,k}$。对 $p_i$ 的一根 $b_{i,a}$ 定义
$$
     W_{i,a}=\sum_{(s,k)\ne(i,a)}
                e_s\deg_x(b_{i,a}-b_{s,k}) .
$$
这里每一根只列一次，权为相应的 $e_s$，与分母的 $R_s$ 有区别。根互异来自可分性和各曲线不同。若该根对应极阶 $d$，则
$$
               \operatorname{ord}\Theta_i=d(W_{i,a}-e_i)-e_i .
$$
因为 $dx$ 的阶为 $-d-1$，$p_{i,b}$ 给本曲线其余各根的差，$\prod_{s\ne i}p_s^{e_s}$ 给其他曲线的根差。共轭根的值相同。

## G4377b　上下界之间有间隔

在 $o\in O_i$，由 G4376，
$$
                    W_{i,a}\ge e_i+e_i/d_o+m(e_i+1).
$$
在 $P_i^*$，记 $d=d_i^*$。由 $\deg(\operatorname{div}\Theta_i)=-2e_i$ 与 $\sum_o d_o=n_i-d$，
$$
                W_{i,a}\le e_i-\frac{e_i+m(e_i+1)(n_i-d)}d .
$$
所以 $P_i^*$ 是唯一的极点。每条支撑各有且只有一个轨道满足 $W_{i,a}<e_i$。若平面内的曲线已经是完整直线，则 $d=n_i$ 且第二个不等式为等式。
