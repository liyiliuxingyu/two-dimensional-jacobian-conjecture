# 无穷远先出现的两个泛函

## G5980a　保留全部导数项

沿用 G5979 的 $h\in V$。置
$$
       A(h)=\lambda(hU^2),\qquad B(h)=\lambda(hxU^2) .
$$
这两项是复数，因为两乘积的权严格小于 $T+m$。又 $hU$ 权严格小于 $T$，故 $\lambda(hU)=0$。用 [G5818](../cubic-minors-20261231/fourcolumns90.md) 的平方恒等式，记 $y=SR'/(RS')$，则
$$
 \begin{aligned}
   \lambda(h\Phi)={}& A(h)\frac{R'^2}{R}
                        +B(h)\frac{R'^2}{R^2}\\
        &+\frac{S'^2}{R}\lambda\left(
                  h\frac{(1+y xU/S)^2}{1-x/R}\right).
 \end{aligned}
$$
其中本应还有 $2R'S'/R$ 乘 $\lambda(hU)$ 的一项，它已被严格权界消去。$A,B$ 的名字只在这一段内代表两行。

## G5980b　尾项从哪一次开始

分母按 $x/R$ 展开，分子取 $(xU/S)^i$，$0\le i\le2$。因 $h$ 权小于 $w$，
$$
     \deg_s\lambda(hx^n(xU)^i)
                    \le i+\lfloor n/m\rfloor-1 .
$$
事实上扣掉 $T$ 后小于 $mi+n-m+1$，取整即得。代回 $s=S$ 并除以 $R^n S^i$，次数至多 $-e+e\lfloor n/m\rfloor-nd$。$y$ 有界，此界随 $n$ 趋于负无穷。再乘 $S'^2/R$，最后一行至多为 $e-d-2$ 次。故最先的 $d-e+1$ 个负次项完全由 $A,B$ 给出。
