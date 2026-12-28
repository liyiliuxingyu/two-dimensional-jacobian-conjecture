# 两个像芽任意高的接触

## G1975a　首项落在轴上时的两种阶

沿用 G1974，假设 $H_*>0$，于是 $R,N$ 都有限且 $R/r=N/n$。可重选底参数使 $X(t)=t^R$。对每个轴上首根 $w$，置
$$
 \alpha=\frac{R}{mr},\quad v_0=w t^\alpha,\quad
 h_w=\operatorname{ord}_t\big(Y_1(t)-Y(v_0^m)\big)>N .
$$
这里 $w^{mr}=1$，$Y$ 取自 G1970。因像芽不同，$h_w$ 有限，可以非整数。令
$$
                 \beta_w=\frac{h_w+(mr-1)\alpha}{e}.
$$
则此根给出恰好 $e$ 个普通解，$v,z$ 两个首项分别为 $w t^\alpha,\ c t^{\beta_w}$，$c$ 为某个非零数的全部 $e$ 次根。两个首系数唯一确定解。

确实在缩放图中解第一式，$Z=0$ 时恰好 $v=v_0$。第二式对 $Z$ 积分，与 G1972 同样得到 $Z^e$ 乘单位，右边按 $t$ 计的阶为 $h_w-N$。故原来的 $z$ 阶为
$$
              a A/L+(h_w-N)/e
                          =\{h_w+(mr-1)\alpha\}/e .
$$
单位的常数项非零，取根后关于 $Z$ 可逆，故首系数给唯一解。全部此类解与 G1974 的非轴解按次数相加恰为 $\mu$。

## G1975b　无需展开单位的全部项

记 $\operatorname{den}$ 为有理数的正分母。按相同的 $h=h_w$ 分组，记组内 $w$ 的个数为 $p_h$，相应 $\beta=\beta_w$。商曲面上的每条支满足
$$
 \boxed{\begin{aligned}
      k_h&=\operatorname{lcm}(\operatorname{den}(j\beta),
                                           \operatorname{den} h),\\
      I_h&=k_h\beta,\qquad
      \text{支数}=\frac{e p_h}{j k_h}.
 \end{aligned}}                                               \tag{1975}
$$
按 $t$ 正向转动，$h$ 不变。商群作用下 $w$ 乘以 $\zeta^{-e}$，其 $m$ 次幂不变，故 $h$ 也不变。转动 $k$ 圈后回到同一个商解，等价于存在 $\zeta^j=1$ 使
$$
    \exp(2\pi\mathrm i k\beta)=\zeta,\qquad
    \exp(2\pi\mathrm i k\alpha)=\zeta^{-e}.
$$
充分性来自两个首系数的唯一性。消去 $\zeta$ 就是 $kj\beta$ 与 $k(\alpha+e\beta)=k(R+h)$ 都为整数。这给最小正周期，再由穿孔解上商群自由及计算 $z^j$ 的阶即得 (1975)。不应把接触阶先向下取整。
