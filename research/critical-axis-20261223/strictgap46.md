# 严格宽度下仍有一个精确的差多项式

## G1796a　缩窄首次差异的位置

本章起采用 G1700 的对称条件 $\eta=1$，并设
$$
             C=2,\quad r_0>0,\quad J=B-3=2c-3 .
$$
因此 $L=1,\ \ell=1,\ \tau=1+cr_0,\ d=2\tau-r_0,\ q=2d,\ p=(c-3)d-\tau$。记 $S=p+q=(c-1)d-\tau$。$S$ 与 $J$ 要分开使用。由 (1702)、(1704a) 有
$$
        2B\tau\le a,\qquad
        (2J-1)(a+2)\le B((J-2)q+S)\le B(5J-8)\tau .
$$
因而 $a<5B\tau/2$。置
$$
        n=a/2,\qquad i=\lfloor a/B\rfloor,\qquad
                   b=\lfloor nd/\tau\rfloor .
$$
这里 $a$ 偶由 G1400a 得到。由 (1702)，
$$
        2\le i+b-a\le\lfloor i/\tau\rfloor\le2 .
$$

## G1796b　两个因子恰好用满次数

因 $b<5Bd/4<2kd=kq$ 且 $i\le q-1$，G1702a 的两因子为正次数。它们的次数和为 $N-b-i=N-a-2$，取到上界。故
$$
   \boxed{\qquad b=a+2-i,\qquad
       D_a=\gamma X^{kq-b}(X+1)^{q-i},\quad \gamma\ne0 .\qquad} \tag{1796}
$$
这个式子也适用于 $r_0=0$ 的 $C=2$，此时恰退回 (1789)。下文凡比较 $\tau$ 和 $d-\tau$ 时均使用严格宽度。
