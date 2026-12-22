# 三重根处的七次方

## G1660a　同一个非零常数

固定 G1659 的一个底值，在此固定正规化，使 $f^{15}P,f^{10}Q$ 的首式分别为 $S^3,S^2$。设 $\alpha_i$ 为三重根，记
$$
            a_i=\left.\frac{S(t)}{(t-\alpha_i)^3}\right|_{t=\alpha_i}.
$$
在每组取 $f=s^{-2},\ t=\alpha_i+\beta_i f+s^{-3}w$。由 G1659a，最高层分别为 $s^3 a_i^3 D_i(w),s^2 a_i^2 H_i(w)$，首一的 $D_i,H_i$ 次数为九、六。原外积乘上坐标变换的行列式 $-2s^4$，不含 $\alpha_i,\beta_i$。故
$$
                   a_i^5(2H_iD_i'-3D_iH_i')=\lambda\ne0
$$
与 $i$ 无关。由 [G1584](../remainders-20261222/eventerminal43.md) 记 $\tau_i=[w^{-1}]\sqrt {H_i}$，平移 $w$ 不改这个系数。该章的 $a=2\tau_i,\ 6c^2=a^3$，在其对称中心 $H_i(0)=c,\ D_i'(0)=7a^2/8$。故外积括号的平方为 $49a^7/96$，$\tau_i\ne0$。

由 G1533b，每个三重组对 G1659b 末式的贡献就是 $z_i=a_i\tau_i$，所选开根由同一个 $S$ 确定。因此
$$
        \boxed{\qquad \sum_i z_i=0,\qquad
           a_i^3 z_i^7=\frac{96\lambda^2}{49\cdot2^7}\ne0 .\qquad} \tag{1660}
$$
尤其不可能恰有一个三重根。各 $a_i$ 含同处所有其他根的贡献，不能将它们各自改为一。
