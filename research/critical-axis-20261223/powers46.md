# 二的全部幂次

## G1764a　不需要试除的部分

在 G1755 的假设下，有
$$
  \boxed{\qquad c=2^e,\quad e\ge2
             \quad\Longrightarrow\quad\beta_-=-\beta_+ .\qquad} \tag{1764}
$$
此时 $m=1,\ K=1,\ J_0=0$。当 $e\ge15$ 时，取 $u=\lfloor(e-1)/2\rfloor$。有
$$
 4\le u\le e-2,\qquad
    10(e+1-u)\le2^u\le\sqrt{c/2}.
$$
中间所需的下界在 $e=15,16$ 时为九十、一百，均不超过一百二十八。$e$ 每升二，左侧增加十，右侧加倍。由 G1763 即得结论。

## G1764b　较小指数

对 $7\le e\le14$，由 $L\mid C,\ L\mid2A^2-1$ 推出
$$
                       L\mid2(c-1)^2-1 .
$$
在 $(c/2,c-3]$ 内逐个试除，只有两行，
$$
 \begin{array}{c|r|r}
    e&c& L\\ \hline
    9&512&367\\
    14&16384&10481
 \end{array}
$$
见[整数程序](binary46.py)和[输出](binary.log)。故所有候选均有 $L\le 3c/4$。此时取 $u=e-2$，有 $D=c/4\ge32$，$k=3$，满足 (1763)。最后 $2\le e\le6$ 为 [G1330](../action-20261222/finite40.md) 已检验的五个数。这证明了 (1764)。

与三的幂次相同，若 $r_0=0$，并无 (1755) 的空缺，本章不适用。
