# 第一行固定二次模型的伸缩

## G7615a　改记前五列中的两个常数

令 $x=w_1,y=w_2,z_0=w_3$，保留 $\epsilon=(3r-1)^{-1},\ \kappa=r\epsilon$。为区分几何变量 $z$，本段只用 $z_0$ 表示三次式的常数项。写
$$
      e_i=2/L-3+i,\qquad
      a_i=\tfrac12 r\epsilon^2\big(r-1+r(2-i)\big)(3-i).
$$
则 [G7563](../quadratic-edge-20270102/translatecurve111.md) 的第一、五列分别为 $a_i w_i,e_i w_i$。特别
$$
                 e_0=-\frac{6r-5}{2r-1}\ne0,\qquad
                 a_0=\frac{3r\epsilon}{2}.
$$
这里 $a_i$ 都是局部记号，参数族中的 $a_0$ 仍取零。

## G7615b　第一次消去

在 [G7612](clearcolumn112.md) 完成列加法后，零行只有第一和第五列非零，故 $\lambda-c_2\rho=-a_0/e_0$。记
$$
                    U_i=(a_i-a_0 e_i/e_0)w_i .
$$
对余下各行，常数项变为 $U_i$，末列保持 $N_i$。行列式则提取第五列的零行因子 $e_0$，符号为正。此处尚未用 $b^2$ 的平方关系。
