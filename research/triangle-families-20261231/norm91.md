# 四次高度的全部参数

## G5889a　三次范数保留所有低系数

取 $m=4$，写 $P=px^2+kx+C$，$Q=x^4+\ell x^2$。由参数次数，$L=x+b$，$H=c$，其中 $b,c$ 为常数。令 $W=x-D$。在 $u^3=3au+W$ 下取 $y^2$ 的迹除以六，取 $y^3$ 的迹除以三，得到
$$
 \begin{aligned}
       P&=aL^2+WLc+a^2c^2,\\
       Q+\alpha x+\beta
         &=WL^3+6a^2L^2c+3aWLc^2+(W^2-2a^3)c^3 .
 \end{aligned}
$$
反向也成立，因为 $y$ 迹为零，这两个迹决定其首一特征多项式。也可直接代入验算。见 [G5424](../extra-meridians-20261231/twotraces85.md)。

## G5889b　第一轮消元

比较 $Q$ 的三次项及 $P$ 的二次项，得 $D=3b,\ c=p-a$。二次以下尚需的等式与 $\ell$ 分别为
$$
 \begin{aligned}
  k&=2b(2a-p),\\
  C&=(4a-3p)b^2+a^2(p-a)^2,\\
  \ell&=-6b^2+p^3+3pa^2-4a^3 .
 \end{aligned}
$$
一次项为
$$
 \alpha=-2b(6a^3-3a^2p-6ap^2+4b^2+3p^3).
$$
所以 $b=0$ 的成员斜率全为零。这里只需 $a,b$ 两个未知数。上式没有假设 $P$ 恰为二次。
