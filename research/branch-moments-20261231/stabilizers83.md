# 稳定子数与非负限制

## G5313a　互逆权的和

置 $b$ 为下方普通支数，$b(a)=\#\{i:J_i\nmid a\}$。由 G5312 和 $(q_i,J_i)=1$，
$$
    \Delta_a+\Delta_{-a}
       =2\delta_R+1-\epsilon_a-b(a)
                    +2\lambda_c-\lambda_{c-a}-\lambda_{c+a}.
$$
正规化后互逆权的迹行列式阶恰为 $R_*+b(a)$。事实上每对代表幂相乘在下方参数 $s=w^{J_i}$ 上给出一或 $s$。盘 $t=s^{h_i}$ 对迹的贡献是 $h_i-1$，多乘 $s$ 再加一。允许吸收参数单位，配对的常数因子可由上方迹除 $j$ 消去。因此
$$
         \mathcal D_a=R_*+b(a)+\Delta_a+\Delta_{-a},
$$
与 G5310 一致。

## G5313b　只给厚轴数据时可用的限制

由每个 $\Delta_a\ge0$ 得
$$
      \sum_i\left\{\frac{a q_i}{J_i}\right\}
         \le\delta_R+\lambda_c-\lambda_{c-a}+\frac aj ,
                    \qquad 0\le a<j .
$$
同时 $\nu_a\le\nu_0$，因为 G5312 的第一式是严格小于一的整数。又对 $a\ne0$ 有 $\nu_a+\nu_{-a}=2\nu_0+1-b(a)$，故 $b(a)\ge1$。其实 $a=1$ 的分数和分母约成 $j$，所以各 $J_i$ 的最小公倍数必须为 $j$，也能推出同一结论。

这些是对支数据的必要条件。只知道互逆权和，还不能恢复每个 $q_i$。
