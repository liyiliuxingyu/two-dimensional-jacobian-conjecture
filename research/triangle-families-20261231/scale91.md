# 把二次插值的所有分母清掉

## G5903a　另取三倍横坐标

现令 $x=3X$，此处 $x$ 为辅助变量。写
$$
 \begin{gathered}
 S=x-3r,\quad Z=x^2+3bx+9c,\quad L=9\lambda_0,\\
 A=6b+1,\qquad B=9b^2+18c-9r,\quad C=54bc-3L+27r^2,\\
 D_*(x)=x^3+Ax^2+Bx+C=27D(x/3).
 \end{gathered}
$$
于是 $S=3s,\ Z=9z$。$D_*$ 的判别式 $\Delta_*$ 为 $729\Delta$，因为每一对根差乘三，共三对并取平方。令 $T_*=27T=S^3-3LS+Z^2$。有 $T_*(x)-T_*(0)=xD_*(x)$。

## G5903b　其余三个式子

直接由 G5898 得
$$
 \begin{aligned}
 K_*&=81K=Z(S^2-L)-p Z^2,\\
 V_*&=729V=-36ZS(S^2-L)-27p(S^4-2LS^2)-8Z^3,\\
 U_*&=11664U=48S(S^2-5L)^2+9p^2(10LS^2-5S^4)\\
    &\quad+160Z^2(S^2-3L)-60pS(S^2-L)Z-120pZ^3 .
 \end{aligned}
$$
以下按首一 $D_*$ 取余。$K_*$ 的二次余项恒零，因 $L$ 已解出。全程无需任何依赖参数的除法。
