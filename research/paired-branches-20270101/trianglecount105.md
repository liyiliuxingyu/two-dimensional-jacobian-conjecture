# 去掉共用首项后的三角形计数

## G7058a　沿纵次逆序求和

固定 $O$，保留 $d,z,s$。要求 $1\le n\le Kz,\ j\ge0,\ h\ge1$ 且 $zj+sh=nd$。令
$$
                 l=Kd-j,\qquad N=Kz-n.
$$
则 $1\le l\le Kd,\ 0\le N<zl/d$，且 $N\equiv Szl\bmod s$。反向，后一严格界保证 $N<Kz$，还原得 $n\ge1$，而 $(z l-Nd)/s$ 为正整数，故这是一一对应。

固定 $l$，$N$ 的个数为
$$
              \left\lceil\frac{zl}{sd}
                              -\left\{\frac{Szl}{s}\right\}\right\rceil .
$$
即使最小非负余数已经达到上界，括号内仍大于负一，因而该公式给零。若上界本身是可取余类，严格不等号会删去端点，不能改用向下取整再加一。

## G7058b　剩余误差的周期

令 $b=(Sd-1)/s$，则 $(b,d)=1$。由 $\lceil x\rceil=x+\{-x\}$，
$$
       C_O[K]=\sum_{l=1}^{Kd}\left(
          \frac{zl}{sd}-\left\{\frac{Szl}{s}\right\}
                       +\left\{\frac{bzl}{d}\right\}\right).
$$
最后一项每 $d$ 个下标的总和为 $(d-g_O)/2$，因为 $g_O=\gcd(z,d)$，分母约去后每个余类重复 $g_O$ 次。中间项与 G7042 的周期完全相同。这里正好出现两个不同的模数。
