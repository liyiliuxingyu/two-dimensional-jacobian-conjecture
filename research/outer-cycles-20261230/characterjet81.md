# 厚轴上要量哪一个长度

## G5089a　从第一坐标构造

在 $W=\mathbb C((v))[z]/z^e$ 内置 $L=\mathbb C[[v]][z]/z^e$，定义
$$
   t_*=v^p\sum_{i=0}^{e-1}\binom{1/m}{i}
                   \left(\frac{X-v^{pm}}{v^{pm}}\right)^i,\qquad
   H=L[t_*]\subset W .
$$
$t_*^m=X$，$t_*$ 模 $z$ 是 $v^p$，并且 $t_*$ 不变。按 [G2035](../axis-defect-20261226/root49.md)，在 $W$ 中 $Y=y(t_*)$。也可保持 $X$ 固定，解 $v=v(z,v_0)$，$v(0,v_0)=v_0$。此时 $t_*=v_0^p$，$Y$ 对 $z$ 的导数为 $-z^{e-1}J_0/X_v$，模 $z^e$ 的常数项就给所称等式。

## G5089b　为每个特征标计数

一律令群在函数上以代入给定坐标变换作用。特征标 $\ell$ 指乘 $\zeta^\ell$，记
$$
                  \lambda_\ell=\dim_{\mathbb C}(H/L)_\ell.
$$
$H$ 由 $z^i t_*^a$ 在 $\mathbb C[[v]]$ 上生成，$0\le i<e,\ 0\le a<m$。它在 $z$ 的各项只有有界极阶，故商有限维。算时可以取这些列的 $v^b$ 倍，$b\ge0$，只保留负幂，直到所有列为零。同一列的每个非零单项式 $v^d z^i$ 都有同一权 $i-ed$。

$L$ 未必在乘 $t_*$ 下封闭。$\lambda_\ell$ 首先是复向量空间的维数，不能据此直接把 $L$ 当作 $\mathbb C[[t]]$ 格。
