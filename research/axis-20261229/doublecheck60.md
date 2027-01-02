# 第二条核对路径及计算边界

## G3403a　把最后的符号比较改写成多项式证书

在 G3401 置 $y=2\sin(\phi/3)$。则 $2t=3y-y^3$，(3401) 的上界等价于 $(2-y^2)z<y$。由 $(1-tz)x=t-z$，
$$
 \begin{aligned}
  2(1-tz)(x-y)&=(1-y^2)\big(y-(2-y^2)z\big),\\
  (1-tz)(t-x)&=z(1-t^2).
 \end{aligned}
$$
这给出 $0<y<x<t<1$。且在 $2T=3x-x^3$ 时
$$
 \begin{aligned}
  4B(x,t)={}&x^3(1-x^2)^3\\
     &+4(T-t)\big(2(1-x^2)^3+(T-t)(8T+4t+x^3-9x)\big)>0 .
 \end{aligned}
$$
此处 $T>t$ 用 $3-x^2-xy-y^2>0$。对较大的 $r$，只取 G3396a、G3397a 的首阶部分和 G3399–G3401。这些步骤均不需要 $r=2$。由
$$
    2x^2\big(2h-t(h^2+1)\big)=
       (3x-x^3-2t)(1+x^2)+x(1-x^2)^2>0
$$
重得 [G3153](../projection-gap-20261228/quadraticmark57.md) 所需的严格矛盾。这里没有把二阶矩等式用于 $r=2$。

## G3403b　分别核验了什么

[AxisCubic.lean](AxisCubic.lean) 从上述有序域假设证明区间、末段符号和两类排除所需的代数结论，见 [9 条依赖](axislean.log)。[AxisMoments.lean](AxisMoments.lean) 的前两条定理验证五矩中的递推及 (3398) 的消元，后两条用于下文，见 [4 条依赖](mlean.log)。

[精确脚本](moments60.py) 还把 $N$ 先除掉，从三次反解直接核对 G3394 的系数。对 $R=3,\ldots,16$，在代入五矩简式之前即用有理多项式最大公因式核对 (3395a) 与 (3396) 互素，见[输出](moments.log)。这些验证没有把割线积分、相位比较、局部根组和 Keller 对的前置归约形式化。
