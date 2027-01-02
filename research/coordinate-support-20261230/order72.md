# 未取幂时的精确下界

## G4375a　按局部除子清分母

由 [G4011](../conjugate-axis-20261230/units67.md) 设 $M_{ij}=\operatorname{ord}_{B_j}p_i$。若 $o\in O_i\cap B_j$，在该处有
$$
      \operatorname{div}(1/x)=R_j B_j,\qquad
             \operatorname{div}(p_i)=C_i+M_{ij}B_j .
$$
第一式用 $x$ 为态射，第二式只需删去不经过该点的曲线。令 $A=T/p_i$。因为 $T$ 正则且沿 $C_i$ 消失，$A$ 除 $B_j$ 外没有极点，沿 $B_j$ 的阶至少为 $-M_{ij}$。所以
$$
                          A^{R_j}(1/x)^{M_{ij}}
$$
沿所有素曲线都无极点，正规性给出它在该点正则。限制到 $C_i$，结合 G4374 得
$$
      \operatorname{ord}_o\theta_i\ \ge\ m d_o-
                   \left\lfloor M_{ij} d_o/R_j\right\rfloor .
$$

## G4375b　复查单条支撑

若 $M_{ij}\le0$，微分至少有 $md_o$ 阶零。若 $M_{ij}<0$，右边还要增加至少一。单支撑时 $M_{ii}=-1$，故 [G4306](../quartic-support-20261230/axisextension71.md) 的结论成立，而且增加量至少为 $\lceil d_o/R_i\rceil$。在 $M_{ij}>0$ 时不能这样推理。

同一论证对 $(U-Q_1)/p_i$、$(V-P)/p_i$ 分别成立。若 $s\ne i$，则 $p_s$ 在附近的除子只含 $M_{sj}B_j$，故 $p_s^{R_j}(1/x)^{-M_{sj}}$ 和其逆都正则。于是
$$
                \operatorname{ord}_o(p_s|_{C_i})=M_{sj}d_o/R_j .
$$
