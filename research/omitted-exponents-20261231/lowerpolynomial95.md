# 下层也满足一个首面微分方程

## G6265a　构造两个多项式

$\bar R$ 只有零、一、无穷三个可能分歧值，在一上方只有指定点可能分歧。设次数为 $d_0$。由 Riemann–Hurwitz，零极点的不同位置总数为 $\bar s+1$，因
$$
              2d_0-2=2d_0-\#\{\text{零极位置}\}+\bar s-1 .
$$
令 $\mathcal B$ 为 $\bar R(X^y)$ 的全部不同零极位置，置
$$
 \begin{aligned}
         F_0(X)&=\prod_{x\in\mathcal B}(X-x),\\
         H_0(X)&=\prod_{x\in\mathcal B}(X-x)^{\mu(x^y)} .
 \end{aligned}
$$
共有 $1+y\bar s$ 个位置，包括零。每个位置的带符号阶为 $c(x^y)q(x^y)$，总和为零。于是
$$
       \deg H_0=be\,\bar U',\qquad
             \bar R(X^y)=F_0(X)^e/H_0(X)^{n/b} .
$$
分母按各个整数指数相乘，等式常数由无穷值一决定。

## G6265b　归一为一

$\bar R(X^y)$ 的对数导数乘 $F_0$ 在有限处无极点。在无穷，该函数本身与一的差有 $y\bar s$ 阶，故对数导数乘 $F_0$ 趋于非零常数。于是乘积为非零常数。将 $F_0$ 乘以一个适当非零常数得到 $F_1$，则
$$
                     \boxed{\quad
               F_1'-\nu(H_0'/H_0)F_1=1 .\quad}
$$
这里只对 $\bar R$ 的自变量作仿射换元，值域 $0,1,\infty$ 的含义均未改变。
