# 中心终止层的斜率与长度

## G1737a　一个直接可用的分数

沿 (1729)，设 $v>0$，取 (1736) 的中心伸缩指数 $\sigma=p/q$，$\gcd(p,q)=1$。由 G1736 和 G1725b 的终止等式，
$$
 \begin{gathered}
         (1+\beta/2)(2+2v\sigma)=e+\sigma,\qquad
       \sigma=\frac{e-\beta-2}{v(\beta+2)-1}>\frac1r,\\
       \boxed{\quad\mu_\alpha=2v+n+(2v-1)(1+2v\sigma).\quad}   \tag{1737}
 \end{gathered}
$$
确实第一层在根外有 $r$ 条变化阶 $2d/r$ 的临界根。非零根簇有 $r$ 条变化阶 $n/r$ 的临界根。中心簇剩下 $2v-1$ 条，都有变化阶 $2+2v\sigma$。各自减一再按重数相加即得。$n$ 仍按 (1729a) 定义。

## G1737b　两个低次余数

中心终止层首式次数为 $2v,\beta v$，各根单纯，由 (1735) 前的旋转论证，各首式的所有幂次分别同其最高幂模 $q$ 同余。特别
$$
        2v\bmod q\in\{0,1\},\quad
        \beta v\bmod q\in\{0,1\},\quad\gcd(q,v)=1 .
$$
最后一式由 $q\mid v(\beta+2)-1$。若 $q>2$，则 $q\mid2v-1$，进而 $q\mid\beta$。若 $v$ 奇，由 $e$ 偶、$\beta$ 奇知 $\sigma$ 的既约分母为偶数，故 $q=2$。若 $v$ 偶，分母为奇数。

(1737) 需要 $v>0$。在 $v=0$ 的情形只有非零根簇，仍用 G1723a 的 $\mu_\alpha=n-1$。
