# 七次负方向的六行数据

## G4645a　总零阶至多多出一

设 $\alpha=-a/h$，$a>0$，$\gcd(a,h)=1$。$b$ 在星点零阶为 $q=ta$。由 G4641，有限缺点首指数 $\lambda>0$，$b$ 在这些点的总极阶 $J=L\lambda$ 为整数。两式合为
$$
                   0\le J-q<t(1-a/h).
$$
故 $a<h$，且 $\deg_x f(x,0)=J-q$。逐一代入 G4642 的三组可得
$$
 \begin{array}{c|c|c|c|c|c|c}
   h&t&a&d&L&q&J\\\hline
   2&2&1&4&3&2&2\\
   2&3&1&6&1&3&3,\ 4\\
   3&2&1&6&1&2&2,\ 3\\
   3&2&2&6&1&4&4
 \end{array}
$$
末列展开为六种。$q$ 在本组只表示 $b$ 的零阶。

## G4645b　平面曲线全是乘法群

除第一行外 $L=1$，故只有一个有限缺点。第一行 $\lambda=2/3$，每个 $d_o$ 需使 $d_o\lambda$ 为整数，故 $3\mid d_o$。总和为三，也只能有一点。

在完备化上取星点为 $S=0$，有限缺点为 $S=\infty$。平面部分就是 $S\ne0,\infty$，两个坐标均是 Laurent 多项式，且
$$
           \operatorname{ord}_0 x=-d,\quad
           \operatorname{ord}_\infty x=-L,\quad
           \operatorname{ord}_0 b=q,\quad
           \operatorname{ord}_\infty b=-J .
$$
