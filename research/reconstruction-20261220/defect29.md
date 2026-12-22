# 在原变量中检验精确误差

## G580a　仅用多项式运算给出公式

沿用 G579，取 $a=1$，在 $x,y$ 中直接定义
$$
\begin{aligned}
    z&=x^3y-x,\quad h=1+x(z+b),\\
    W_*&=h(hy+1-x^2y)-b(z+b),\qquad w=h W_* .
\end{aligned}                                                    \tag{580}
$$
对 $x\ne0$ 记 $t=h/x$。由 $z=x^3y-x$ 有
$$
   w=t^3 z+t^2+b t,\qquad w/t=x W_* .
$$
令 $A_*= (A+b)/w^2$、$B_*=(B-c)/w$、$C_*=(C_1+1)/w$，这是 G579 的三个多项式。写
$$
 \begin{aligned}
      U_* &=h(x^2 y-1)+1+2xW_* B_*(w)+F(w),\\
      V_* &=z+(xW_*)^2 A_*(w)+xW_* C_*(w)+D_1(w).
 \end{aligned}                                                    \tag{580a}
$$
直接代入验证 $U_*=U(w,1/t)$、$V_*=V(w,1/t)$。并且
$$
               \{U_*,V_*\}_{x,y}
                         =1+h\frac{\mathcal E(w)}{3w^3}.      \tag{580b}
$$
这是因为 $dx\wedge dy=-x^{-1}dt\wedge dz$ 而 $dw\wedge dQ=t\,dt\wedge dz$，相除得 $-h$，且 $-hJ=1$。使用 (579b) 即得。$w^3\mid\mathcal E$ 已由 (579) 和 $D_2=3$ 保证。

## G580b　双向算法的边界

由于 $w$ 非常值、$h\ne0$，这组公式给出雅可比恒为一当且仅当 $\mathcal E=0$。无须先枚举 $U_*,V_*$ 的所有二维系数。若成立，取 $x\to\infty,\ y=(x+z)/x^3$，固定 $z$ 使 $z+b\ne0$。此时 $t\to z+b$，故 $w,Q$ 有有限极限，再次验证不可能有多项式逆。

对这组指定形式，检验单变量恒等式与检验平面常数行列式等价。没有证明每一个假想反例都出于这组形式。
