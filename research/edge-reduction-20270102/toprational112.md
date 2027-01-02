# 首一边式和形式根的近似

## G7608a　保留任意零参数

取 $k\ge3,r=k-1,L=2r-1$。沿 [G7571](twosigns112.md) 使用首一式
$$
          A=p^{3k}f(1/p),\quad D=p^{3r}g(1/p),\quad
                        kAD'-r A'D=\gamma p .
$$
两者在零点有单零，$\gamma\ne0$。令 $h=p^3g(1/p)^{1/r}$，首项固定为 $p^3$，故 $D=h^r$。与 [G7557](../quadratic-edge-20270102/nextorders111.md) 的差别只在 $D$ 的符号已归一。

置 $N=3(k+r)-2=6r+1$。[G7570](rightdegree112.md) 说明 $D^k-A^r$ 的次数恰为 $3kr-N$。由于 $h^k$ 与 $A$ 同首项，二者之差乘以 $r$ 项的几何和才是两幂之差。

## G7608b　相对误差的确切次序

在 $p=\infty$，有
$$
          \frac{A}{h^k}=1+O(p^{-N})
$$
且误差首项非零。事实上该比值的 $r$ 次幂与一相差恰好 $N$ 阶，除以首项为 $r$ 的几何和即可。故
$$
                       A/D=h+O(p^{3-N}).
$$
因 $3-N\le-10$，[G7563](../quadratic-edge-20270102/translatecurve111.md) 所用的 $w_0,\ldots,w_5$ 全部可直接从有理函数 $A/D$ 在无穷远的展开读取。
