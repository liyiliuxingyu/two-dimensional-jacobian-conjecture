# 在根簇外按距离重新计重

## G3986a　取一个给定中心

对 $H$ 的每个根 $y_j$ 记
$$
     E_j=\max(0,-\operatorname{ord}_{z_0}(y_j-\phi)-d_*) .
$$
根重合时按零贡献。将 $H=H_0(t)\prod(y-y_j)$ 代入 G3982b，得到
$$
 \begin{aligned}
           s &= r D_\beta-sd_*-\sum E_j,\\
        \sum E_j &= s(J-1)-(s+1)G_0 .
 \end{aligned}                                               \tag{3986}
$$
第二行代入 G3972 和 $d_*=r+s+1$。这是等式，故 $J>1$ 时右侧必须严格为正，因为别的每一簇都有 $m>0$ 个根。

## G3986b　对 V 根的对应等式

对 $V-v_*$ 的各根定义同样的超出量 $E_j^V$。此时最低幂是 $-n$，故
$$
   \sum E_j^V=r\operatorname{ord}_\beta L-nd_*+n
                    =n(J-G_0)-J\deg P_V .
$$
最后一步由 $\deg P_V=(m+\ell+1)n-\ell\operatorname{ord}_\beta L$。两式逐个中心成立，不能再把右端当成已对所有中心求和的结果。

当 $J=1$ 时 $G_0=0$，第二式给 $n-\deg P_V$，恰为落在该簇外的根数。各根超出量的平均为一，仍须检查它们各自的取值。
