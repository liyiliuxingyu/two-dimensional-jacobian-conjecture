# 数值拉回与面积的极除子

## G6591a　逐行核实分母

令 $\epsilon$ 在 $E,B_\infty$ 处取一，其余取零。设
$$
 \begin{aligned}
 v_E&=m-1,\quad v_{B_\infty}=v_{B_0}=m,\quad v_{H_\infty}=2,\\
 v_{E_j^\pm}&=m-j\quad(1\le j<m).
 \end{aligned}
$$
沿链各行是等差数列的二阶差，末端补零。中心一行是 $2m-2(m-1)-2$，无穷截面一行是 $2m-m-m$。余下两行各给 $2m-2$。因此 $Mv=(2m-2)\epsilon$。用每个收缩分量 $C$ 记数值拉回
$$
         D^*=D+\sum_C \frac{v_C}{2m-2}C,\qquad
         (D^*)^2=-1+\frac{m-1+m}{2m-2}=\frac1{2m-2}.
$$

## G6591b　另一组系数

面积 $dZ\wedge dz/z^m$ 在仿射曲面无零极点。在 $D$ 上按 G6588 代入得极阶二，因 $dW\wedge dt$ 在两次吹起后沿 $D$ 的阶是二，而面积等于 $-dW\wedge dt/t^2$。

将其余极阶写为 $w_C$。由伴随有 $Mw=(b_C-2)_C+2\epsilon$，其中 $b_C=-C^2$。保持 $v$ 在 $B_0,H_\infty,E_j^\pm$ 的值，把 $E,B_\infty$ 分别改为一和二，即得解。特别无穷截面行现在为 $2m-m-2=m-2$。两组系数一般不同。
