# 第一条边的三个整数

## G2926a　正贡献之和

记 $[x]_+=\max(x,0)$，置
$$
    J_*=[J_0]_++\sum_{i=1}^v[J_i]_+,\quad
    s_*=\frac{l-1}{K}=\frac{\Delta_c^+}{W},\quad
    e_*=\operatorname{den}\left(\frac{j\lambda_0}{W}\right).
$$
由 G2921 和 G2925 计算极阶，在每个 $C_*$ 上
$$
                    \deg\Psi=J_*/\lambda_0>0.                  \tag{2926}
$$
特别 $\lambda_0\mid J_*$。这里 $J_0$ 不乘 $K$，非零轨道中每个 $J_i$ 也只加一遍。$s_*$ 为正整数，见 G251a–b。

## G2926b　无穷穿孔在非零值上的分布

由 G2923，$b_+\mid\lambda_0$，而 $b_1=\operatorname{lcm}(b_+,\operatorname{den}(l/B))$。因此
$$
                   e_*=\frac{b_1}{\gcd(b_1,\lambda_0)} .
$$
若 $e_*=1$，首边首式公共底 $H$ 的所有根重数均被 $\operatorname{den}(l/B)$ 整除，包括零根重数 $L$。于是 $H^{l/B}$ 为多项式。由 G251b 的原函数方程，可将特解减去此多项式的常数倍而降至低于 $l$ 次。新解必须在 $H$ 的所有不同根处为零，次数至少二，在无穷再比较却必须为 $l$，矛盾。故 $e_*\ge2$。

由 G2923 和 G2925，每个 $C_*$ 的 $\phi_c/\lambda_0$ 个无穷穿孔均布于 $e_*$ 个不同非零值上，局部次数都是 $\delta_c$。按任一个值的纤维求和，
$$
                   J_*\ge\Delta_c^+/e_* .                     \tag{2926a}
$$
也可直接用保持 $C_*$ 的 $W/\lambda_0$ 阶根旋转及 (2924) 求得这个分布。
