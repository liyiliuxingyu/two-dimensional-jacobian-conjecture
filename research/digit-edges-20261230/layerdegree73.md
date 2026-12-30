# 一次判别式中可以整段使用的条件

## G4476a　同一个素因子覆盖全部非整层

在 [G4351](../quartic-support-20261230/shiftsetup71.md) 中，若 $q$ 和 $M$ 有共同素因子 $\pi\ge5$，则同一个 $\pi$ 对后段每个非整数指数 $i$ 都给出 G4475b，因为 $A$ 的最简分母必含 $\pi$。于是 [G4270](../axis-contact-20261230/latesystem70.md) 里的这些系数矩阵全可逆。

例如 $q=5,\ a=1,\ h=10j+3,\ j\ge0$，有
$$
   n=30j+10,\quad M=5(3j+1),\quad p=7h,\quad
                      \ell=h+1,\quad k=3\ell-2=n .
$$
$p\equiv1\bmod5$，$i=4$ 非整指数，$n/k=1$ 满足相应同余。取 $j=6$ 即 G4466 的 $M=95$。没有预设这些整数参数的几何实现。

## G4476b　共同根的数域次数

若只有 $2n+1\not\equiv0\bmod\pi$，则每个共同根在 $\mathbb Q$ 上的次数仍至多为 $M\bmod\pi$。对所有满足条件的 $\pi\mid q,\ \pi\ge5$ 可取这些上界的最小值。特别是余数为一时，若存在共同根，它必须是有理数。由 [G4354](../quartic-support-20261230/spacing71.md)、[G4356](../quartic-support-20261230/negativeone71.md) 的实根检查和 [G4351](../quartic-support-20261230/shiftsetup71.md) 的非退化条件，可只检查负实的 $x=1+X$。

这不处理 $\alpha'$ 为整数的零列，也不能把 $i=q$ 的同参数关系当作两个不同参数。仍需另查非齐次相容性。
