# 高次数时先用多项式性再比较三次

## G5965a　次数门槛

令 $U=-K_x,\ W=xU+ms$。用 [G5844](../cubic-minors-20261231/remainder90.md) 写 $R=A(S)+D$，其中 $d=\deg R=re,\ e=\deg S>1,\ r\ge2,\ 0<v=\deg D<e$。记 $h=\deg H$ 如 G5961b。设
$$
                         h-2<(r-1)e .
$$
按 G5963a 取 $E^+$，其中 $U^2=A_0+sA_1,\ xU^2=B_0+sB_1$。对消去 $E^+$ 的行 $L$，由 [G5818](../cubic-minors-20261231/fourcolumns90.md) 和 G5961b 得多项式
$$
       L(K_1)=\frac{H(S')^2}{R}L\left(\frac{(1+y xU/S)^2}{1-x/R}\right),
            \qquad y=SR'/(RS') .
$$
因 $W$ 权低于 $m$，括号投影为 $O(1/S)$，故右端趋零。于是括号投影恒零。$xW$ 仍在基空间，因 $\deg c_j\le m-2$。在 G5963b 的分解中 $C_2$ 为常数，因 $xW^2$ 权严格低于 $2m+1$，若 $\omega<1$ 则由 G5964b 甚至低于 $2m$。

## G5965b　相同的比较适用于每一层

置 $p=R/S^r$。按 $S^{-1}$ 展开，系数为 $1/p,y$ 的多项式，分母第 $i$ 项从标号 $ri-\lfloor i/m\rfloor$ 或更后开始。若前面各层在 $L$ 下恒零，则下一层函数 $f(p,y)$ 满足
$$
         f(a,r)=0,\qquad a f_p(a,r)+(v/e-r)f_y(a,r)=0,
                   \qquad a=\operatorname{lc}(A).
$$
首式取极限。次式把 $R$ 改为 $A(S)$ 比较，首变化向量为 $(a,v/e-r)D/A(S)$。系数若非零，两式之差的首次数不被 $e$ 整除，而比较式只有 $S$ 的整次幂，实际式为零。
