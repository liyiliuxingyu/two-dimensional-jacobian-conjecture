# 从外积的正则性得到全部整除

## G4266a　只检验有限个根

沿用 G4265，取 $V=f-C(W)$。设 $J=\mathcal L U$，$U$ 是普通多项式。由 [G623](../discriminant-20261220/moves30.md) 的外积关系，
$$
         dV\wedge dU=-D(f)J S^{-2}\,dS\wedge df .
$$
若 $U\in\mathcal R$，则 $D(f)J\in\mathbb C[S,S^{-1},f]$。反过来假定这个关于 $J$ 的条件。对 $D$ 的根 $c$，令 $t=f-c$。固定一般 $S$ 展开，$W=fD(f)^2/S^2+\beta D(f)/S$ 给
$$
          V=c-C(0)+t(1+b/S)+O(t^2),\qquad
                    b=-\beta C'(0)D'(c) .
$$

## G4266b　不能出现正幂系数的极部

按 [G630](../discriminant-20261220/criterion30.md) 的思路，若 $U=t^{-k}v(S)+\cdots$，$k>0$，则 $v$ 只含正幂且非零。因为 G4265 中非正次部分不会有极点。此时 $V_f U_S-V_S U_f$ 的 $t^{-k}$ 系数为
$$
                  (1+b/S)v'(S)-k b v(S)/S^2 .
$$
其中 $v'$ 的最高次不能消失，违反外积条件。于是对每个根 $c$ 都没有极点，对每个 $S^j$ 分别得到 G4265 的整除。

因此 $U\in\mathcal R$ 当且仅当 $D(f)J$ 属于上述 Laurent 环。反向模型中外积在 $S\ne0$ 图上正则，此条件已经满足。若任意指定一个多项式 $J$，则不能省去外积条件。
