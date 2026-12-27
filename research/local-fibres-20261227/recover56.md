# 由所有局部部分拼回活动曲面

## G2902a　无穷的符号

置 $\phi_\infty=\gcd(A,B)$，
$$
  \beta_\infty=\gcd(A-B,\{h_i:i\in I_\infty\}),\qquad
  \mathcal H_\infty=\sum_{i\in I_\infty}(e_i-1)h_i .
$$
按 G442–443 取平凡商。$x^{-1}(\Delta_\infty)$ 有 $p\beta_\infty$ 个连通部分，每个有 $\phi_\infty/\beta_\infty$ 条边界，共同亏格记为 $\gamma_\infty$。由 G443a，
$$
  2\beta_\infty\gamma_\infty
            =2\beta_\infty-\phi_\infty-(A-B)+\mathcal H_\infty .
$$
这里也可在 $x$ 的大圆顺时针使用 $dV=-dx/U_y$，每圈绕数为 $(A-B)/\phi_\infty$，符号与高重根相反。

## G2902b　核对 Euler 特征

令 $n=|\mathcal C|$。$C$ 有 $n+1$ 条边界，故 $\chi(x^{-1}(C))=pB(1-n)$。全体局部部分沿圆与之粘合，不改变 Euler 特征之和。由 $\sum_c A_c=A$ 得
$$
 \begin{aligned}
 \frac1p\chi(\mathcal A_u)
  &=B(1-n)+(A-B)-\mathcal H_\infty\\
  &\qquad+\sum_{c\in\mathcal C}(B-A_c+K_c-\mathcal H_c)\\
  &=K_*-\mathcal H.
 \end{aligned}                                                  \tag{2902}
$$
恰好恢复 G2885。这里没有将有限底盘内的轴算进无穷区域，也没有将 $x=c$ 的原平面点视为缺少的点。注意式中 $B(1-n)$ 在高重根超过一个时不可丢掉。
