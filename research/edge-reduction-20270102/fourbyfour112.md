# 剩下的四行与两个不消失的常数

## G7617a　四阶行列式

置 $E_i=A_i+\rho B_i$。按列 $(1,b,b^2,\rho)$，变换后的四阶矩阵为
$$
     W=\begin{pmatrix}
           A_2&2\kappa x&3&B_2\\
           A_3&2\kappa y&x&B_3\\
           A_4&0&0&B_4\\
           A_5&-4\kappa w_4&0&B_5
        \end{pmatrix},\qquad
                       \det M_6=-3e_0\det W .
$$
四个方程均保留首坐标为一这一要求。即使把第三坐标暂记为独立的 $v_*$，第四行也不涉及这个新变量。

## G7617b　计算第四和第五个常数项

令 $t_1=a_1-a_0 e_1/e_0$。直接通分得
$$
 \begin{aligned}
      A_4&=s_4 w_4,\quad
       s_4=\frac{2r(2r-1)(3r+2)\epsilon^2}{6r-5},\\
      A_5&=s_5 w_5+t_1 x w_4/3,\quad
       s_5=\frac{5r(6r^2-2r-1)\epsilon^2}{6r-5}.
 \end{aligned}
$$
对整数 $r\ge2$，$s_4,s_5$ 都在有理数中严格为正。此处只断言这两个有理常数非零，没有对 $w_4,w_5$ 的复数值作符号假设。
