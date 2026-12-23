# 终点下降的真实尺度

## G1844a　不引入分数幂系数

取 $w=u^{d/2},\ X=u^\tau Y$，则 $x=u^{r_0/2}Y$。令
$$
       A_\pm=u^{-kq\tau}\mathcal U_\pm
                    =u^{qL}U,\qquad
       B_\pm=u^{-kp\tau}\mathcal V_\pm
                    =u^{pL}V .
$$
变换等式来自 $cd-k\tau=L$，$U,V$ 在相应两端取值。由 G1400a，$kq$ 个重根在 $X$ 上阶至少 $2\tau/d$，故伸缩后各贡献一个 $u^\tau$ 因子，其余根有界。第二目标同理。由 $w$ 只出现偶次幂，$A_\pm,B_\pm$ 都属于 $\mathbb C[Y,u]$，即使 $d$ 为奇数也成立。

$A_\pm$ 中 $u^hY^I$ 与 $\mathcal U_\pm$ 中 $w^{2a}X^I$ 一一对应，
$$
                  h=da+\tau(I-kq),\qquad a\ge0.              \tag{1844}
$$
第二目标把 $q$ 换为 $p$。记 $P_\pm=A_\pm(Y,0),\ Q_\pm=B_\pm(Y,0)$，由常数层 $X^{kq}(X+1)^q$ 及其对应式可知，首式分别为 $kq,kp$ 次首一。

## G1844b　按任一正层比较

变换行列式如 [G1799](../critical-axis-20261223/jacobian46.md)，由 $2SL=d(B-3)-r_0$ 得两端共同的等式
$$
    (A_\pm)_Y\{pL B_\pm-u(B_\pm)_u\}
      -\{qL A_\pm-u(A_\pm)_u\}(B_\pm)_Y
                  =K(1-u^d)^{B-3},\quad K=d\kappa_0/2\ne0 . \tag{1844a}
$$
两端共同的非零首项和共同的正层一样重要。
