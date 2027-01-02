# 低次修正的次数和两种作用

## G7010a　只需前两个非零相位

对 G7009 的一般根，置
$$
    S_i=\frac1{ep}\sum_\nu z_\nu^{ie},\quad i=1,2,\qquad
        A_1=-S_1,\qquad C_1=(S_1^2-S_2)/2.
$$
因纵首系数恒定，它们都是 $w$ 的多项式。因 $2e<pB$，幂和不涉及 $u_0$。旋转使其他非 $e$ 倍相位的幂和消失。简单组对 $S_i-b^{ie}$ 的贡献为 $O(w^{ie-B})$，中心组为 $O(w^{-ie\lambda})$。故 $S_1-b^e=O(w^{-e\lambda})$，$S_2-b^{2e}=O(w^{-4})$。

写 $s=z^e,\ T=s^2+A_1s+C_1$。由平方差得
$$
    T(w,b^e)=O(w^{-4}),\qquad
     \deg A_1=e,\qquad \deg C_1\le c=e(1-\lambda).
$$
若 $C_1=0$，约定次数为负无穷。

## G7010b　换底余类

取本原三次单位根 $\omega$。因 $B\equiv0\bmod3$，$(w,z)\mapsto(\omega w,\omega z)$ 保持原坐标，因而把 $w$ 上全部根同时乘 $\omega$ 得 $\omega w$ 上的根。故
$$
              A_1(\omega w)=\omega^e A_1(w),\qquad
              C_1(\omega w)=\omega^{2e} C_1(w).
$$
所以 $C_1$ 每个非零项的次数均模三余二。用此余类时并未假定 $\zeta$ 是三次单位根。一个作用固定底，另一个同时旋转换底变量和根。
