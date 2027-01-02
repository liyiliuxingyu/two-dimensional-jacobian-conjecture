# 二阶修正在每个允许参数上都非零

## G3273a　把相位比较与次数界分开

令 $l=2R-2\ge4$，仍以 $P_j^\nu(t)$ 表示 $N(u)^{-\nu}$ 的第 $j$ 个系数。此处 [G3152](../projection-gap-20261228/companiongap57.md) 中的整数 $R-\lfloor p/r\rfloor$ 等于一。故 G3153a 的计算仍成立，即
$$
 \begin{gathered}
 P_l^{1/3}(t)=0,\qquad \kappa C=-a+bu,\qquad \kappa\ne0,\\
 a=(l+1)P_{l+1}^{-1/3}(t),\qquad
 b=(l-2/3)P_l^{-1/3}(t).
 \end{gathered}
$$
由 [G3154](../projection-gap-20261228/realzeros57.md) 的正权正交，$t$ 全实且 $0<|t|<1$。又 $N'(\lambda_i)^2=4(t^2-1)$，因此
$$
            \boxed{\quad
       \kappa^2 D_1=\frac{R-1}{2(t^2-1)}
                 \big(t(a^2+b^2)-2ab\big).\quad}             \tag{3273}
$$

## G3273b　重新核算相位的符号

[G3155](../projection-gap-20261228/phasecompare57.md) 及 [G3156](../projection-gap-20261228/phasebound57.md) 的实变量不等式只用 $l$ 偶、$l\ge4$ 和 $P_l^{1/3}(t)=0$。在正根 $t=\sin\phi$，两个偶解除以各自非零初值，初相位同为零。相位差在 $2\phi/3$ 与 $\pi/3+16/(11\pi)$ 之间，右界严格小于 $\pi/2$。故 $b\ne0$，且 $a/b=\sin\phi+\cos\phi\,J$，其中 $0<J<\cot(\phi/2)$。

复核最后的常数时，前半区间的上界可取 $33/40+(1+99/70)(67/100)/10$，后半区间可取 $(11/10)(67/100)+8/31$，两者均严格小于一。后一界用 $2l/(3l-2)\le4/5$。所以 $t(a^2+b^2)-2ab<0$。负根用奇偶性取反。于是
$$
                       \kappa^2 D_1/t\in\mathbb R_{>0}.
$$
这说明 $D_1$ 必不消失。符号断言针对归一化组合，未假设原坐标下各系数为实数。
