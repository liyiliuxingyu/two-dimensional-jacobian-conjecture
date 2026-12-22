# 三次投影的一般分类

## G1269a　有理函数不能有简单极项

由 G1268 与 G1258 的同一偏导论证，$R=\alpha X+\beta$，$S=\lambda Y+\eta(X)$，其中 $\lambda\alpha=1$，$\eta$ 为有理函数，$d_Z=1$。纵向首项给 $A(\alpha X+\beta)\lambda^b=A(X)$。若 $\lambda=1$，因 $A$ 非常数，先得 $\beta=0$，再由 $P$ 非常值的纵向限制排除 $\eta\ne0$。故 $\lambda\ne1$。

$\eta$ 仍由 (1258) 的中心公式给出，把 $X/\lambda$ 替换成 $\alpha X+\beta$。因 $[X^a]P=Y^b$，$m$ 在无穷趋零，所以 $\eta(\infty)=0$。在 $Y$ 恒定的直线上，由 (1246)
$$
                   dW=-(\alpha X+\beta)\eta'(X)dX .
$$
左边是有理函数微分，因为 $d_Z=1$。右边在任一点的留数是 $\alpha$ 倍的 $\eta\,dX$ 留数，故每个简单极项都消失。由 $n=\deg\eta=3$，只能有一处三阶极点。

## G1269b　固定中心

仿射变换 $X\mapsto\alpha X+\beta$ 的不动点必为该极点。否则在对应竖线上还有一个有限不动点，局部可逆性给矛盾。记中心为 $c$，则 $A(c)=0$，且
$$
   \boxed{\begin{gathered}
       n=3\ \Longrightarrow\ d_Z=1,\qquad
       R=c+(X-c)/\lambda,\\
       S=\lambda Y+c_2/(X-c)^2+c_3/(X-c)^3,\qquad
                c_3\ne0,\quad\lambda^L=1,\quad\lambda^2\ne1 .
   \end{gathered}}                                            \tag{1269}
$$
$\lambda^L=1$ 由 G1244 或 (1245)，三阶系数由中心公式含因子 $\lambda^3-\lambda$。合并 [G1248](../critical-20261221/birational39.md)，任何 $d_Z>1$ 的分量都有 $n\ge4$。
