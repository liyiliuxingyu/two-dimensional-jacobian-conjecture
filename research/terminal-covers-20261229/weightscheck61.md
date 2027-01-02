# 非零权末步的形式核对

## G3531a　清分母

[CrossBounds.lean](CrossBounds.lean) 用整数记 $R,l,\gamma,H$ 及其余参数，将 (3529) 的分母逐一清去。先核对 $H=ad-1$ 下的三个基本界和 $(B+1)q$ 的系数上界。再证明随 $\gamma$ 递增的比较、$l\ge2R$ 的界和 $\gamma\ge R+1,\ l=R$ 的界。

在 $l=\gamma=R$ 的末项中，令 $i=p_\xi$，以 $z_0$ 记整数 $\deg M_*$。由 $iH\le aRp$ 得
$$
           (ak-1)p\le(p-i)H .
$$
与非最大根上的次数估计相乘，给
$$
          (R-k)(ak-1)p\le(z_0-p)kH .
$$
用 $k((a+1)R-H)\le2(R-k)(ak-1)$ 消去右边所需的差额。文件中最后一条定理直接推出 $p(H+(a+1)R)\le2z_0H$。

## G3531b　边界

九条定理的依赖见 [crosslean.log](crosslean.log)。这些引理核对整数运算。由 Keller 映射得到源像稠密、临界参数的方向、各高度一素因子上的局部阶和有理函数分母的论证仍是手写证明。
