# 每个节点的极限函数

## G3016a　以缩放变量取系数

在 $C_N$ 上用 G3015 的前缀
$$
                    D^{>\nu}=\sum_{\rho>\nu}
                                c_\rho\zeta^{B\rho} T^\rho .
$$
取 G3014 的实际提升，定义
$$
          \Psi_N=\lim_{\varepsilon\to0}
                       \varepsilon^j(\Omega-D^{>\nu}).
$$
沿用 G2920 的共同开根，使 $\varepsilon^{-j}=T^\nu$。归一化的缩放方程对 $\varepsilon$ 全纯，解的系数由递推为原点坐标 $\xi,\eta$ 的有理函数。$\Omega$ 因而为有限极部的收敛 Laurent 级数。G3015 排除减去前缀后的一切更高项。因此上述极限正是 $\Omega$ 的 $\varepsilon^{-j}$ 系数，在每个紧截面上全纯一致收敛，且能延至完备曲线为亚纯函数。

## G3016b　旋转和微分

令 $\rho^{pW}=1$，把 $\varepsilon$ 乘 $\rho$，保持原变量不变。则 $t$ 不变、$z$ 乘 $\rho$。缩放提升也按此规则变换，因为归一化方程不变且解唯一。比较系数得
$$
  \Psi_N(t,\rho z)=\rho^j\Psi_N(t,z),\qquad
  \Psi_N=z^j F_N(t),\qquad
             d\Psi_N=-\frac{k}{pW}\eta\,\frac{dt}{t}.            \tag{3016}
$$
第二项由对根取平均，$F_N(t)$ 有理。微分式由
$d\xi/\xi\wedge d\eta=\eta\,dt/t\wedge dz/z$ 及归一化首式关于 $\log z$ 的导数求得，先在环面，再亚纯延拓。若 $L=0$，$t$ 在 $\eta=0$ 的局部次数为 $f$，因此 $\eta\,dt/t$ 在该点的首项为 $f\,d\eta$，仍不消失。
