# 旋转平均使第一条边的次数唯一

## G6829a　以中心为原点平均

按 G6815，[G251](../rulings-20261219/edges18.md) 中的第一条边已经出现在 $R=t,\ K=1,\ W=t$。原线首式平移至中心原点后微分方程仍为
$$
                   F'-\frac{t-1}{t}\frac{L'}L F=1 .
$$
因为这次平移是首变量的常数平移。将 $F$ 换成 $e^{-1}\sum_{\zeta^e=1}\zeta^{-1} F(\zeta Y)$ 仍为解，因 $L(\zeta Y)=\zeta^d L(Y)$。平均解非零，且在 $L$ 的 $e+1$ 个不同根处均消失。故比较最高次，平均解的次数为
$$
     \ell_F=\frac{B(t-1)}{t},\qquad e+1\le\ell_F<B,\qquad
                           \ell_F\equiv1\pmod e .
$$
$B<2e$ 使 $\ell_F=e+1$。该平均使用实际中心旋转，与边斜率分母 $K=1$ 提供的平凡同余不同。

## G6829b　整数化的参数

置 $g=d-1$。上述等式与 G6828 合并为
$$
 gt=B,\qquad g(t-1)=e+1,\qquad
 \theta=\frac{e}{dS-1},\qquad k=\frac{ep}{dS-1}<\frac ed .
$$
这里 $t\ge3$，且 $\gcd(e,t)=1$ 因 $t\mid B$。$k$ 和 $t$ 均不依赖于所选极点。最后一个严格界由 $dq>1$ 得到。特别 $gk<e$，这是即将用于 G6827 的权上界。
