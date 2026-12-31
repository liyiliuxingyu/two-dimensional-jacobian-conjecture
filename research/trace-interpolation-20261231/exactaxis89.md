# 不预设轴上参数的第一项

## G5750a　在同一点消去分母

暂取 $h>4d$。记 $\mathcal R=x^d/\mathcal L=\alpha x^d+\cdots$，以区别于标号次数 $R$。在 $X=0$ 有 $\xi=-L$，选择 $\nu T_0^s\sim-L$。因此
$$
 \nu T_0^s=-L\sqrt{1+F_t\mathcal R^2},\qquad
 1+P=\frac{C_3-\mathcal R C_2+\mathcal R^2 C_1-\mathcal R^3 C_0}
          {R_0(1+F_t\mathcal R^2)^{3/2}} .
$$
取 $c_*=3F_tR_0/2$。从 G5732 逐行取首次可能变化的一项。依 $C_3-R_0,C_2,C_1-c_*,C_0$ 的顺序，最低次数分别是 $4d,3d,2d,d$，系数为
$$
 \kappa c_*\left(\frac{\alpha^4}{8d},
  -\frac{2\alpha^3}{h-3d},-\frac{3\alpha^2}{2h-2d},
  -\frac{2\alpha}{3h-d}\right).
$$

## G5750b　先消掉二次幂

用 $R_0,c_*$ 取代第一、第三项中的 $C_3,C_1$ 后，所得常数和二次幂与分母先两项相同。故 $P$ 至少从 $4d$ 开始。将以上四个变化计入后有
$$
 \begin{aligned}
 \frac{[x^{4d}]P}{F_t^2\alpha^4}
  &=\frac{3h}{8d}-\frac38+\frac{6h}{3h-d}
       -\frac{9h}{2h-2d}+\frac{6h}{h-3d}\\
  &=\frac{9(h+d)^4}{8d(3h-d)(h-d)(h-3d)}=:A_* .
 \end{aligned}
$$
故此阶确实出现。$h=8d$ 给 $A_*=59049/6440$。这里不需要先引用 [G5073](../ramification-traces-20261230/leadingpsi80.md) 给出的非消失性。
