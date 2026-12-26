# 变化图中各根之间的接触

## G698a　按底值选一簇

取下表中的任一行。除 (697a) 的 $h=1$ 可先平移 $z$ 外，均以 $z=0$ 为中心。取 $x=Y^{-1}$。
$$
 \begin{array}{c|c|c|c}
   &\text{底值}& f & w\\ \hline
   (697a)& \infty&1/(t-\gamma)&s\\
   (697b)& b' & t-b' &h-a
 \end{array}                                                  \tag{698}
$$
$w$ 只是本表中的整数。纤维的约化分量记 $C_i$，包括所有真轴及可能的普通直线。记 $R_i=\operatorname{ord}_{C_i} f,\ e_i=1+\lambda_i$，普通直线取 $\lambda_i=0$。由 (695) 记 $K_i=g k_i$。有
$$
               \sum_i R_i k_i=h,\qquad
               \sum_i\lambda_i k_i=w-1 .                     \tag{698a}
$$
每个 $C_i$ 在这张图上有 $k_i$ 条根 $z=z_j(x)$，以 $i(j)$ 表示它们的分量。各根都趋向零。事实上该底值只有这一个极限中心。一般 $U$ 截面避开各分量的临界点，故列出的根两两不同。根可直接由直线参数在无穷反解 $U$ 后代入 $H$ 得到，允许分数幂。

## G698b　两个局部乘积

简写 $R(j)=R_{i(j)},\ \lambda(j)=\lambda_{i(j)}$。则在原点邻域有
$$
 \begin{aligned}
      f&=u_1\prod_j(z-z_j(x))^{R(j)},\\
      \omega&=x^{-2}u_2\prod_j(z-z_j(x))^{\lambda(j)}
                                             dx\wedge dz ,
 \end{aligned}                                                \tag{698b}
$$
$u_1,u_2$ 皆为全纯单位。按 Puiseux 共轭合并乘积。第一式中 $f$ 在 $x\ne0$ 的小双圆盘里没有极点，由 G695 的计数可排除趋向原点的极点。它在 $x=0$ 一般点有非零有限值，作为亚纯函数只需检验极因子，故全纯。再用 $f(0,z)$ 在零点的 $h$ 阶零点与 Weierstrass 预备定理。第二式用 $U=x^{-N}$ 和 (696)，$x^2\omega$ 在 $x=0$ 上的系数正比于 $d'(z)$，零阶为 $w-1$，由 (698a) 恰好用尽。

称两根的接触为 $p_{jl}=\operatorname{ord}_x(z_j-z_l)>0$。这是根差本身的阶，取 $U$ 开根后得到，尚未比较同一轴在另一坐标系的截断。
