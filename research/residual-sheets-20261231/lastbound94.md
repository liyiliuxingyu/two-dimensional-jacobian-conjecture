# 最后一次分母增长要求盘外缺额足够小

## G6195a　保留末段以前的全部误差

记 $C_j$ 为 [G6065](../corner-valuations-20261231/layerbase93.md) 的旋转和。由逐项合并，
$$
          \sum_{i=1}^j(\alpha_i-\alpha'_{i+1})/b_i=P-C_j .
$$
令 $l$ 为 G6189 的下标，置
$$
     E=\sum_{i<l}\frac{\alpha_i-\alpha_{i+1}}{b_i}
                                      \left(\frac{s}{a_i}-1\right)\ge0 .
$$
于是在 G6194 中，$sQ=P-C_j+E+(\rho/b)(s/a-1)$。用 $pq s/M=P-F/M$ 以及 $n=b\rho$，得
$$
         \boxed{\quad b^2(C_j-F/M)+n
                      > b^2 E+\frac s a\left(n-\frac1{\bar u}\right).\quad}
$$
右侧两项非负。此式仍允许 $n=1$ 且 $\bar u=1$。

## G6195b　两个无需上层整数的结果

定义 $K=C_j+\rho/b$。由 $s/a\ge1$ 先后得到
$$
                  F/M<K,\qquad F/M<C_j+1/b^2 .
$$
更精确地 $F/M<C_j+1/(b^2\bar u)-E$。当 $n>1$ 时，
$$
                \frac a s>\frac{n-1}{b^2(C_j-F/M)+n}.
$$
这里下界分母由 G6195a 已知严格正。若只有一次分母增长，设该项为 $\rho=n/b$，则 $C_j=\rho(1-1/b)$，$E=0$。上式的分母简化为 $bn-b^2 F/M$。第二个必要条件和 $F\ge q$ 还给下层次数的严格下界
$$
                         M>\frac{q b^2}{b^2 C_j+1}.
$$
这些式子只要求下层非平凡。
