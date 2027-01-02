# 共同参数的分歧必须落在一次系数的零点

## G7831a　保留乘法因子

由 [G7830](gcdpair115.md) 逐项代回 [G7828](simplerow115.md) 的第二行，
$$
 \begin{aligned}
 J_1=\theta'\big(&C^2(PQ'-QP')(\theta)\\
                 &+2D(\theta)(Uq-Vp)\big).
 \end{aligned}
$$
因此 $\theta'\mid J_1$。这不仅限制有限零点的集合，也限制重数。若 $\theta(s)-\theta(s_0)$ 在 $s_0$ 恰有 $e_0$ 阶零，则 $e_0-1\le\operatorname{ord}_{s_0}J_1$。

## G7831b　次数界可以达到

取任意非常值 $\theta$，$F=X^2/2,\ G=\theta(s)$。行列式为 $X\theta'(s)$，轴像有公共参数 $\theta$，上式取等。这说明当其他临界分量和所取直线相交时，不能无条件去掉 $\theta'$ 的非恒定可能。

本证明只要求常数行和一次行正确，所有更高的 $X$ 系数都不会进入。故也可用于横向只计算到二阶、轴方向仍为完整多项式的情形。
