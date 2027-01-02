# 任意根数的同时插值核

## G6731a　多项式及其导数

固定 $a\ge2$，令 $d_0=1$，$d_{i+1}/d_i=(ai+1)/(a(i+1))$。置
$$
 B_{a,j}(s)=s\sum_{i=0}^{j-1}d_i(1-s^a)^i,\qquad
                         k_{a,j}=(a(j-1)+1)d_{j-1} .
$$
微分后令 $x=1-s^a$。$x^i$ 系数中 $(ai+1)d_i$ 与 $-a(i+1)d_{i+1}$ 消去，最后只剩
$$
                    B'_{a,j}=k_{a,j}(1-s^a)^{j-1}.
$$
所以 $B_{a,j}(\zeta)=\zeta$ 且差值在 $s=\zeta$ 处恰有 $j$ 阶零点。$a=2$ 时为 G6699 的核。

## G6731b　每一项外积仍为零次

令 $\mathcal D=\partial_r+a r^{a-1}\partial_A$，则 $\mathcal D z=0$。设
$$
          u_*=\sum_{b,j} h_{bj} B_{a,j}(r/W_b)/(z-b)^j .
$$
$u_*$ 给出所有要求的主部，因为 $1-(r/W_b)^a=(z-b)/(A-b)$。又 $\mathcal D(r/W_b)=(z-b)W_b^{-a-1}$，故
$$
                  \mathcal Du_*=\sum_{b,j} k_{a,j} h_{bj} W_b^{-aj-1}.
$$
$u-u_*$ 是 $\mathcal E[r]$ 中的多项式，且仍在 $r\mapsto\zeta r$ 下乘 $\zeta$。
