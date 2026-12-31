# 归一化降次为一时的两个损失

## G5664a　固定参数

接 G5662，假定有非空真分量并，且 $a=1$。有
$$
 \begin{gathered}
  d=g,\quad g\equiv2\bmod5,\quad g\ge2,\quad
        E=4v+1,\quad s=gE,\quad h=4gv,\quad t=2h,\\
  M=16g,\quad B=4s-b_*,\qquad
                    b_*=4j-1=(16g+3)/5 .
 \end{gathered}
$$
特别 $B>3s$，$z\ge h$。仍取 $o$ 为最小正奇标号，$\ell=ov$，$D=oE\le s$。$\sigma_n=S_{nv}$ 是否非零只依赖 $\gcd(n,8g)$。记 $P_k$ 为 $Q^k$ 的多项式部分。

## G5664b　为什么要另选行

[G5629](../split-centers-20261231/quartererrors87.md) 在正偶标号 $m$ 上需要 $am>2$。当 $m=2$ 时，非外侧支可能进入第二个待比较的奇次。即使 $m\ge4$，[G5638](../split-centers-20261231/orderdigits87.md) 的余数上界在 $a=1$ 时也不够。

下文先找一个 $\sigma_{2q}\ne0$ 且 $q\mid g$ 为奇数的标号。然后改用与 $2q$ 同阶的另一个标号，使其首项越过大部分可能引起抵消的次数。整个论证不先假定最小正偶标号有前卷的大次数下界。
