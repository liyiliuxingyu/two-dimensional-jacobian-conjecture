# 保持这一侧次数界的源坐标变换

## G2841a　允许的形式变换

仍固定 G2835 的首式。考虑
$$
 \begin{aligned}
      s_*&=s\left(1+\sum_{i\ge1}t^i u_i(w)\right),&
                         \deg u_i&\le c_i,\\
      w_*&=w+\sum_{i\ge1}t^i v_i(w),&
                         \deg v_i&\le 1+c_i .
 \end{aligned}                                                \tag{2841}
$$
要求 $s_*^{E-1}ds_*\wedge dw_*=s^{E-1}ds\wedge dw$。再称其中 $s_*^E dw_*/E-s^E dw/E$ 留数为零的变换为正合的。闭一形式留数是 $ds/s$ 的常数项，如 G2840。它在所有 (2841) 下不变，因为全微分仍是全微分，$d\log(s_*/s)$ 也是形式全微分。故正合的条件对复合及求逆封闭。

按代入展开，$c_i+c_j\le c_{i+j}$，且每次对 $w$ 微分至少降低一次，故 (2841) 保持 (2835)，同类型变换的复合与逆仍有相同界。逆可逐层求，右边已有的已知项也按上述估计。正合变换还保持 G2840 的 $\mathcal R$，因把 $U\,dV$ 分成 $\chi s^E dw/E$ 和闭形式即可。

## G2841b　单层流

若 $\deg u\le c_i,\ \deg v\le1+c_i$ 且 $(E-i)u+v'=0$，向量场
$$
                    \mathcal D=t^i(u s\partial_s+v\partial_w)
$$
保持上述二形式。其收缩是 $s^{E-i}(u\,dw-v\,ds/s)$。在 $i\ne E$ 或 $v=0$ 时该形式正合。于是 $\exp(\xi\mathcal D)$ 给出 (2841) 的正合变换，每个有限层对 $\xi$ 都是多项式。可直接用一形式的 Lie 导数等于收缩其外微分再加全微分，并从 $\xi=0$ 逐项积分验证正合性。
