# 三个同权未知量

## G967a　可直接复算的公式

沿用 G943 的 $t=1/W,\ [i]=[t^i]$。此处取
$$
  \begin{aligned}
       u_0&=d,\quad u_i=-i s_i-\sum_{j=1}^{i-1}u_j s_{i-j},
                      \qquad u=\sum u_i t^i,\\
       F&=1+xt,\qquad J^\circ=j_3+yt-nx^2 t^2,\\
       h^\circ&=(2-L)/(2m)+(1-L)xt/(2m)-F u .
  \end{aligned}
$$
用 $T_i=[i](Y_*/W^4)$，由 (966) 得
$$
  \begin{aligned}
   a_i&=4-i-L-2(m-1)d,\\
   b_i&=2mp[i](h^\circ)^3-6m\big(z[i-2]h^\circ+l[i-1]h^\circ\big)\\
      &\quad+2(m-1)\sum_{j=1}^i u_j T_{i-j}
                -\frac{m b}{m-1}\big(3l\,{\bf1}_{i=2}+2z\,{\bf1}_{i=3}\big).
  \end{aligned}                                                 \tag{967}
$$
$a_i\le -3n^2-4n+3<0$。前四项取 $T_i=b_i/a_i$；从四到 $\min(7,2d+1)$ 必有
$$
         T_i=[i](p F^3u^2-4F J^\circ u),\qquad
                                E_i=a_i T_i-b_i=0 .
                                                               \tag{967a}
$$

## G967b　权和退化

赋 $x,y,l$ 通常总次数一。因 $z$ 二次、$b$ 一次，$s_i,T_i,E_i$ 均齐次，次数为 $i$。若 $x=0$ 且 $D_1(d)=0$，(965) 的 $D_0$ 恒零，故 $s_i=0$ 对 $1\le i\le2d+1$ 成立，违反 (965b)。特别不能接受三者全零。
