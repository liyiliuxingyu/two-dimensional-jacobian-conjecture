# 任意常数项下的三进外侧尺度

## G587a　目标与输入

**次数命题。** 对任意 $b\in\mathbb C$，若 (578)、(578a) 有多项式解，$\deg B=N\ge2$，则
$$
                          N\not\equiv1\pmod 3 .                \tag{587}
$$
这仅涉及三次伴随的单变量方程。它不预设几何上的奇重或混合类型。以下证明从任意假设复解按 G581a 取得同次数的代数解。置 $c=B(0)=-b/2$。由 G579，
$$
     D(0)=-c^2,\qquad D'(0)=-1,\qquad [w^2]D=3 .
$$
还有 $\deg D=2N$。若小于 $2N$，最高次仅剩 $3B^4$。若大于 $2N$，设 $d=\deg D$，则最高次仅剩 $(3-2d)([w^d]D)^2$，均不可能。

## G587b　包含三个低次项的界

规定三进绝对值 $|3|=1/3$，扩至代数闭包。对正实数 $R$ 写
$$
   M=M(R)=\max_i |D_i| R^i,\qquad
           M\ge\max\{|c|^2,R,R^2/3\}.                         \tag{587a}
$$
因此 $R/M\le1,\ R^3/(3M^2)\le1$，后一项只有 $R=M=3$ 时才可能等于一。定义
$$
        \psi=3^{-3/4}|c|R^2/M^{3/2}.
$$
仅当 $\psi\le1$ 时作以下计算。对 $R$ 为三的有理数幂的情形，取 $|\tau|=R,\ |\Delta|=M$，记
$$
         P(z)=D(\tau z)/\Delta,\qquad
              A(z)=3^{1/4}B(\tau z)/\sqrt{\Delta}.
$$
于是 $P$ 的系数绝对值至多一，且至少一个系数为单位。令
$$
    \alpha=\tau/\Delta,\qquad
    \lambda=\frac{6c\tau^2}{3^{1/4}\Delta^{3/2}},\qquad
    \mu=\frac{3\tau^3}{\Delta^2}.
$$
这三个量均整，且 $|\lambda|=\psi$。这里四次根与平方根固定选择，相应幂保持同一选择。

## G587c　证明 $A$ 的整性

将 (578a) 除以 $\Delta^2$。用 $C=c/\sqrt{\Delta}$，有 $|C|\le1$。完整等式为
$$
\begin{aligned}
 0={}&3P^2-2zPP'+\alpha z P+A^4+\lambda z^2 A-\mu z^3\\
    &-2\sqrt3\, A^2 P+2\cdot 3^{3/4}C A P
           -2\cdot3^{1/4} C A^3-\sqrt3\,\alpha z A^2 .
\end{aligned}                                                   \tag{587b}
$$
若 $A$ 有非整系数，取绝对值最大的系数 $u$，除以 $u^4$ 再约化，只有 $(\overline{A/u})^4$ 留下，矛盾。所以 $A$ 整。特别 $A(0)=3^{1/4}C$ 约化为零，$A'(0)=0$。每个这样的尺度都给出剩余域等式，仍用原字母写成
$$
 \boxed{\quad zP(P'+\alpha)+A^4+\lambda z^2 A-\mu z^3=0 .\quad}       \tag{587c}
$$
$P\ne0$，$[z]P=-\alpha$，$z^2\mid A$，而 $\mu\ne0$ 蕴含 $\alpha\ne0$。后一句由 (587a) 的等号条件得到。允许 $P(0)$ 为零或非零。这里所有次数都指约化后的多项式次数。
