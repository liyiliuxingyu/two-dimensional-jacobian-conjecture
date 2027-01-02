# 配方后只消偶次部分

## G4262a　倒置第一坐标

在 Laurent 多项式环内取
$$
      Z=Q-\beta/(2W),\qquad
      G=-C(W)-\beta^2/(4W),\qquad V=WZ^2+G .
$$
这次 $Z$ 是坐标。换元行列式为一，故
$$
         \mathcal L=(Z^2+G')\partial_Z-2WZ\partial_W .
$$
将 $J(W,Z+\beta/(2W))$ 对 $Z$ 分解为偶、奇两项。偶项 $J_e$ 只可能来自奇次原像。按 G4260 的消元，允许 $i\in\mathbb Z$，对 $n\ge1$ 有
$$
        W^i Z^{2n}\equiv
              -\frac{2n-1}{2n-1-2i}\, W^iG' Z^{2n-2}.
$$
这个分母永不为零。重复操作后得到唯一 Laurent 多项式 $A_e(W)$。

## G4262b　奇次原像

若有解，$A_e=0$。反之若 $A_e=0$，得到唯一奇次 Laurent 原像 $U_o$，满足 $\mathcal L U_o=J_e$。唯一性只需看 $Z$ 的最高次数。

剩下的 $J-J_e$ 是 $Z$ 的奇次部分。偶次输入可写为 $H(W,V)$，$H\in\mathbb C[W,W^{-1},v]$。其像为 $-2WZ H_W(W,V)$，这里偏导固定 $v$。因而只需判定 $(J_e-J)/(2WZ)$ 作为 $W,v$ 的 Laurent 多项式是否有原函数。
