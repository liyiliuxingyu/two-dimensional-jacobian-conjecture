# 统一截到第七项

## G943a　最高四项唯一

以下 $t=1/W$，记 $[i]=[t^i]$，负指标给零。置
$$
 \begin{aligned}
    u=W\nu&=m+1+\sum_{i\ge1}u_i t^i ,
    & u_i&=-i s_i-\sum_{j=1}^{i-1}u_j s_{i-j},\\
    F&=1+xt, & J^\circ&=j_3+yt+(z-px^2/4)t^2 ,\\
    h^\circ=h/W&=(1-m)/(2m)-xt/2-Fu ,
    & T_i&=[i](Y_*/W^4) .
 \end{aligned}
$$
第一式由对数导数得出。$N\ge7$，故 (936) 足以给出全部所需 $s_i$。在 (942)、(942a) 中分别除以 $W^4,W^3$，两式含 $g$ 的项均是 $O(t^{2m+4})$。到 $i=7$ 为止，(942a) 给出
$$
 \begin{aligned}
    a_i&=4-i-(m+1)-2(m-1)(m+1)=5-i-m-2m^2,\\
    b_i&=2mp[i](h^\circ)^3-6m z[i-2]h^\circ
                        +2(m-1)\sum_{j=1}^i u_j T_{i-j},\\
                       a_i T_i&=b_i .
 \end{aligned}                                                 \tag{943}
$$
各 $a_i<0$，依次取 $T_i=b_i/a_i$ 到 $i=3$。

## G943b　后四项给出方程

由 (942)，$L_*/W^4$ 只有零至三次项。因此从 $i=4$ 起依次取
$$
 \boxed{\quad T_i=[i]\big(p F^3u^2-4F J^\circ u\big),
      \qquad E_i=a_i T_i-b_i=0,\quad 4\le i\le7 .\quad}      \tag{943a}
$$
在计算下一个 $b_i$ 时沿用上式给出的 $T_{i-1}$。这些都是权 $i$ 的齐次多项式，系数是 $m$ 的有理函数。
