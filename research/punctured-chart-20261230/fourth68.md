# 高次数分母下还要消掉一次项

## G4117a　奇重型的第四次下降

续取 G4108 的 $\beta=0,\ q=3$，现在 $a\ge2$。G4110 给 $G=0,d_1=0$。将证明 $c=0$。若 $h\equiv2\bmod3$，G4083 允许 $c_2=0$，则 $J_2=cA$。取 $n-2$ 次系数就有 $c=0$。

设 $h\equiv1\bmod3$，允许 $h=1$。此时可令 $c_1=c_4=0$。若 $c\ne0$，定义
$$
             B_2=-c_2 F^{\alpha-2/3}/(c c_0\alpha l) .
$$
由第二层，$A,B_2$ 在 $n-2,n-1,n$ 三个位置系数相同。取第四层，
$$
             J_4/c^2=\frac{(\alpha-1)A}{2F}
                           -\frac{(\alpha-2/3)B_2}{F}.
$$
仍有 $\deg Y_4\le n-4$，$h=1$ 时因乘子在上界为零而在更高次严格为正，归纳仍适用。

## G4117b　两个显式值

用 G4086 分别取指数 $\alpha-1,\alpha-2/3$，同用输入 $(b,-2b)$，得到
$$
 \begin{aligned}
       [t^{n-2}]J_4/c^2&=-\frac{b(6\alpha+1)}{3(4b-1)},\\
       [t^{n-3}]J_4/c^2&=\frac{6\alpha+12b(n-1)-3n+4}{6(4b-1)} .
 \end{aligned}
$$
见 [homogeneous68.py](homogeneous68.py) 的恒等计算。首个值一定非零。
