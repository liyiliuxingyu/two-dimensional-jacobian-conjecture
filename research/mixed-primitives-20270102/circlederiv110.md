# 对整数特征改用原纵坐标取留数

## G7438a　一个不会带来系数扩张的幂

回到 [G7408](mixedinput110.md) 的一般混合情形。对任意整数 $l\ge1$，取 $j=lk+1$，定义在 $y=\infty$ 的形式展开
$$
              \Phi=(G-\lambda)^{l/(3v)} .
$$
其首项为 $h^{\mu l}N^l y^{lk}$，其余逐项由二项式决定，系数在 $\mathbb C(x)$ 中。按 [G7409](rootchoice110.md) 的选择，同一展开写为
$$
                          \Phi=(N/h)^l Z(t)^{lk}.
$$
此处的 $Z$ 在 $t=\infty$ 首项为 $t$。首系数的等式用到了 $3k-1=\mu$。

## G7438b　变量平移与伸缩

因为 $t=h^3y+S_0$，Laurent 多项式的非负次部分不产生 $y^{-1}$ 项，$t^{-2}$ 以下也没有贡献。由 [G7349](../root-jets-20270102/inversevalues109.md) 的形式反演，
$$
 \begin{aligned}
 [y^{-1}]\Phi
   &=h^{-3}(N/h)^l[t^{-1}] Z^{lk}\\
   &=-lk\,h^{-3}(N/h)^l a_{lk+1}
    =-lk\,\omega_{lk+1}/dx .
 \end{aligned}
$$
因此可以先固定低重根，在原 $y$ 坐标对整个整数特征取留数。这里没有把每个反演系数的粗极阶界当作等号。
