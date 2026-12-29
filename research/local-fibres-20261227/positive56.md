# 正方向也有自己的次数区间

## G2988a　切口的负绕数

设 $J_i>0$。取一个 $Q$，令
$$
        L_i^+=\operatorname{lcm}(B_i^\circ,b_+),\qquad
                            a_i^+=L_i^+/B_i^\circ .
$$
同 G2985b 的两次投影，在 $Q$ 的 $\Phi_i/B_i^\circ$ 条切口上，出现 $a_i^+$ 个前缀，每个有 $\Phi_i/L_i^+$ 条切口。

任取一个属于 $Q$ 所在粗盘的前缀 $D^{>l}$，不要求它已出现。给定任一固定 $C'>0$，先将 $a$ 取得充分小，再增大 $|Y|$。当
$$
                      |\Omega_0-D^{>l}|\le C'|Y|^l
$$
时，属于该前缀的切口相对 $\Omega_0$ 绕 $-J_i/\Phi_i$ 周。这由 $\Psi$ 在穿孔的极点得到。其余切口的偏移量为各自前缀加 $O_a(|Y|^l)$，故绕数零。内圈均覆盖相应粗盘边界。于是按重数计，
$$
 \deg_Q(\Omega_0)=\frac{K[i]}{B_i^\circ}
                -{\bf1}_{\{D^{>l}\text{ 出现}\}}\frac{J_i}{L_i^+}.
                                                               \tag{2988}
$$

## G2988b　正方向必有外端

取已出现的前缀，非负性给出
$$
                  \boxed{\quad 0<J_i/a_i^+\le K[i]\le J_i .\quad}
$$
非零方向的上界为 G2929。若 $i=0$，从第二条边起作 G2930 的归纳，得到严格的 $K[0]<J_0$。因此每个正方向确实都产生外端，连同 G2985 有
$$
             \mathcal T_i\ne\varnothing\quad\Longleftrightarrow\quad J_i>0 .
$$
这对一个非零轨道单独成立，不需用别的轨道补偿。
