# 模长差不能跨过一个根

## G4936a　一般的二阶估计

设 $f$ 在 $[0,1]$ 上二次连续可微且 $|f''|\le1$。减去 $f(0)+t f'(0)$ 得 $g(t)$。则 $|g'(t)|\le t$，从而
$$
       |g(t)|\le t^2/2,\qquad |g(x)-g(y)|\le (x^2-y^2)/2
                                      \quad(0\le y\le x).
$$
在 G4931 的正负两侧各抽出一份 $x,y$。余下平移量的和分别为 $k,h$，故各侧平方和分别至多 $k^2,h^2$。由两条零矩关系，
$$
 \begin{aligned}
     \left|\sum_i a_i f(\delta_i)\right|
       &\le (x^2-y^2+k^2+h^2)/2\\
       &=\sigma(h-k)+k^2\le \sigma h .
 \end{aligned}
$$
这里按重数重复平移量，未将每个坐标的权当成一。

## G4936b　两对根

令 $\xi,\eta$ 为 $V$ 在上半平面的两个根，依次取实部较大和较小者。设
$$
           f(d)=\log|C(d,\eta)|-\log|C(d,\xi)|.
$$
下文将核实 $|f''|<1$。若 $l\ge2$，则 $\sigma\le1$，G4936a 给 $|\log|T(\eta)|-\log|T(\xi)||\le h$。由 G4935 必有 $T(\eta)=T(\xi)$。若 $l=1$，这个等式由一次式只有一个根给出。因此在两种情形中均有
$$
                              \sum_i a_i f(\delta_i)=0 .
$$
