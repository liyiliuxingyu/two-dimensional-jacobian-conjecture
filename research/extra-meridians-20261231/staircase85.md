# 参数倍数的有限分层

## G5479a　从公共支撑读取整数区间

将 $\Lambda^+$ 依次写为 $\alpha_1>\cdots>\alpha_s>0$，记 $\alpha_{s+1}=0$，令
$$
         b_0=1,\qquad b_j=\operatorname{lcm}_{i\le j}
                                  \operatorname{den}(\alpha_i).
$$
此处 $b_j$ 重新编号。第 $j$ 层表示保留前 $j$ 项。因 $\alpha_1=p+q$，$j\ge1$。某个倍数 $d$ 能在该层出现，必须有
$$
          b_j\mid d,\qquad d\alpha_j\ge1,\qquad
                  d\alpha_{j+1}<1,\qquad d\le B .
$$
若 $j<s$，则 $0<b_j\alpha_{j+1}<1$，故 $b_{j+1}>b_j$。严格性来自最先省去的一项不能已经在所用分母的格点中。

## G5479b　实际出现的层数

所有 $b_j$ 整除 $B$。每个确实出现且非末层的下标都使下一步的公分母严格增长。因此出现层数至多 $1+\Omega_{\rm pf}(b_s)$，其中 $\Omega_{\rm pf}$ 按重数计素因子。若 $j<k$ 均出现，则第 $j$ 层的任意 $d$ 和第 $k$ 层的任意 $e$ 都有
$$
                   d<1/\alpha_{j+1}\le b_{j+1}\le b_k\le e .
$$
末层一定出现，由 $X$ 极轴的像实现。高重根上的非固有值分量一定不在末层，因 G5478 末段的 $\nu$ 本身是一项且被省去。若 $R$ 非一次，末层因有 $1/B$ 项只能取 $d=B$。
