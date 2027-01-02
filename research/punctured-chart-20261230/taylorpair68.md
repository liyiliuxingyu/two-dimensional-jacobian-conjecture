# 同一个二次式的两个零系数

## G4120a　最高乘子不随下降而变化

给定 G4119 的 $s$，置 $j=p-3s,\ N=n-2s$。则
$$
                          3(N-1)-2j=h>0 .
$$
因 $b\ne0$，$\deg Y_{3s}$ 只能是 $N-1$。次数更高会由非零最高乘子得到超出右端的项，次数更低不能达到右端次数。

令 $\theta=j/3$。在 $t=0$ 的形式级数环内，
$$
              (Y_{3s}/F^\theta)'=
                    \lambda_s t^N/(3F^{\theta+1}) .
$$
所以 $Y_{3s}=\mu F^\theta+O(t^{N+1})$，$\mu\ne0$，否则次数过低而零阶过高。故
$$
                [t^n]F^\alpha=[t^{n-2r}]F^{\alpha-r}=0 .
$$

## G4120b　一个固定的差

两次 $2\theta-N$ 相同。为统一奇偶性，写
$$
 n=2M+\epsilon,\quad \epsilon\in\{0,1\},\qquad
       M=ah+\lceil h/2\rceil .
$$
此处大写 $M$ 专指半次数，旧几何参数为 $m=2a+1$。令
$$
       C=\tfrac12+\epsilon,\qquad
       d=M+\epsilon-\alpha=\tfrac{1+\epsilon}{2}+\tfrac h6,
           \qquad D_*=2d-C=\tfrac12+\tfrac h3>0 .
$$
取 $j=M$ 和 $j=M-r$，所考察的指数均为 $j+\epsilon-d$。这两次 $j$ 之差至多 $a$。
