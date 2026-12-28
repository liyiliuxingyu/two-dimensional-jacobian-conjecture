# 两种三次方程之间的变换

## G3100a　同一组三次根

在 G3090 中记 $\rho=p/q$，把 $P_6,P_5$ 同除以 $\binom{\rho}{3}$，所得为
$$
 \begin{aligned}
 f(T)&=T^3+\tfrac32(\rho-3)T^2+
       \tfrac14(\rho-3)(\rho-4)T+\tfrac{(\rho-3)(\rho-4)(\rho-5)}{120},\\
 v(T)&=3T^2+(\rho-3)T+\tfrac{(\rho-3)(\rho-4)}{20}.
 \end{aligned}
$$
令 $h\ge2,\ q=2h-1,\ \rho=(5h-3)/q$。展开得到
$$
 960q^3 f\left(\frac{g+q}{4q}\right)
    =15g^3-45g^2-15(4h-3)g-(8h-5)(4h-3).
$$
这是 G290 的三次式，参数 $n=h$。因此每张终式图的 $\theta$ 都能用 $g=q(4\theta-1)$ 表示。无需预先把全局情形归约到十五与六。

## G3100b　根的分离性

直接取判别式和结式，
$$
 \begin{aligned}
 \operatorname{disc} f
    &=(\rho-4)(\rho-3)^2(2\rho-5)^2(2\rho-3)/400,\\
 \operatorname{Res}_T(f,Tv)
    &=(\rho-5)(\rho-4)^2(\rho-3)^3(2\rho-3)^2(2\rho-1)/720000 .
 \end{aligned}
$$
在 $2<\rho<5/2$，前者为负，后者非零。故一个根为实数，另两个为互异的共轭非实数，且三个 $T v(T)$ 都非零。这里不对 $f$ 在有理数域上的不可约性作任何假设。
