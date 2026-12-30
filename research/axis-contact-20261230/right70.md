# 一次分母右端的三项乘积

## G4211a　同时记录两种下降

令 $a=1$。用 $x$ 记录总次数的下降，$y$ 记录从 $t^n$ 起的指数下降。沿用 [G4176](../mixed-cubic-20261230/lastlinear69.md)，写 $D(f)=f+d_1$，取
$$
      I=(\gamma/b)x^2y,\qquad J=(d_1/b)x^3 y^2,\qquad
      \Lambda=-3bH.
$$
至总次数下降七的右侧正好为
$$
 \begin{aligned}
         &\Lambda(1+I+J)^h+r_4 x^4y^3(1+I+J)^{h-1}\\
         &\qquad +r_5 x^5y^4(1+I)(1+I+J)^{h-2}\pmod{x^8}.
 \end{aligned}
$$
原因是第三项的独立因子 $f$ 没有 $d_1$。每个幂的二项展开只需三次，$h=2$ 也成立。

## G4211b　两个可能重合的来源

令 $r_3=\Lambda h d_1/b$。在 $x^6y^4$ 处有首项的 $J^2$ 与第二项的 $I$。在 $x^7y^5$ 处有第二项的 $J$ 和第三项的 $I$。所得分别为
$$
     \frac{h-1}{2h\Lambda}r_3^2+(h-1)(\gamma/b)r_4,\qquad
     (h-1)\left(\frac{r_3r_4}{h\Lambda}+\frac{\gamma}{b}r_5\right).
$$
[程序](bracket70.py) 还核对了其余各项，与 [G4177](../mixed-cubic-20261230/seventhright69.md) 一致。结合 G4210 得 [G4179](../mixed-cubic-20261230/recover69.md) 和 [G4180](../mixed-cubic-20261230/finalseventh69.md) 使用的误差等式。
