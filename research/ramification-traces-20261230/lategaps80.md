# 整数幂差较晚时的五次式

## G5068a　使用实际的底参数

其余中心称为第二类，包含 $\omega=1$。此时 $\Psi(T)-\Psi(\omega T)=O(T^{-N})$。写 $u=1/b,\ X=2uy$。因 $T=-cu^{-4}+u^{-2}+O(1)$，由 [G4970](../shift-relations-20261230/fixedcoordinate79.md) 的积分式，$H(\omega T,2uy)-U^\circ$ 乘 $NaT^{N-1}/(32u)$ 后成为
$$
 \begin{aligned}
   &c\left(\omega y-\frac{\omega^2y^5}{5}-\frac45\right)\\
   &\quad+u^2\left(\frac{\omega^2y^5}5-\frac{\omega y^3}3
                                  -\frac15+\frac13\right)+O(u^3).
 \end{aligned}
$$
这里 $\omega^N=1$，故 $(\omega T)^{1-N}/T^{1-N}=\omega$。$\Psi$ 的差经过乘法后只到 $O(u^3)$。$U^\circ=H(T,2u)$，要把它的二次修正也减去。

## G5068b　只有三次单位根需要再看一阶

初式在 $y=0$ 不为零。重根须满足 $\omega y^4=1$。代入初式还要求 $\omega y=1$。这两个条件等价于 $\omega^3=1,\ y=\omega^{-1}$，且此时重数恰二。若 $\omega^3\ne1$，五个根互异，各给一支不分歧的普通解。

若 $\omega=1$，由 [G4990](../shift-relations-20261230/closequintic79.md) 的同一个初式，根一是已知的临界解，另三个根均简单。这里临界解的二重性也由 $H_X(T,2u)=0$ 直接得到。
