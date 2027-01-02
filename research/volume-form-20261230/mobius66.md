# 体积系数和首系数的零点

## G3957a　求导时的常数

写 $K_0=[y^{I-1}]K$。它是非零多项式，因为 $K$ 在 $X$ 正则。G3935 给出
$$
     c_I'=\frac{K_0}{w\lambda^I},\qquad
     K_0^{h_0}=(w/h_0)^{h_0} L^I (R_0')^{h_0} R_0^{1-h_0}.
                                                               \tag{3957}
$$
用 (3956) 并按分子分母都是一次或常数的形式写，得到
$$
       K_0^{h_0}(at+b)^{h_0-1}(ct+d)^{h_0+1}
                                   =C L^I,\qquad C\ne0 .
$$
当分子或分母为常数时，对应因子吸收进 $C$。没有把射影无穷点当成一个有限根。

## G3957b　整除试验

设 $\alpha$ 为 $R_0$ 的有限零，$\beta$ 为其有限极，若存在则
$$
 \begin{aligned}
  I\operatorname{ord}_\alpha L&=h_0\operatorname{ord}_\alpha K_0+h_0-1,\\
  I\operatorname{ord}_\beta L&=h_0\operatorname{ord}_\beta K_0+h_0+1 .
 \end{aligned}
$$
其余有限点的 $L$ 阶均被 $h_0$ 整除，等价于 $[y^w]W$ 在这些位置的阶被 $w$ 整除。若 $h_0>1$，$R_0$ 的每个有限零极点都必为 $[y^w]W$ 的零点。即使 $h_0=1$，若有有限极，仍需 $I\operatorname{ord}_\beta L\ge2$。
