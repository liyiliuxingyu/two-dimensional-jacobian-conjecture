# 对所有外侧循环统一编号

## G5627a　保留可能出现四分之一次幂的情形

假定 G5626 中有非空真分量并。令 $g=\gcd(s,2t)$。因 $\nu_2(t)\ge\nu_2(s)+3$，$g$ 取到 $s$ 的全部二因子。由 $2t=4s-\mu$ 可写
$$
       s=gE,\quad t=8gv,\quad d_0=\mu/4=ga,\quad
       E=4v+a,\quad \gcd(E,16v)=1 .
$$
本节 $a$ 为正奇整数，和 [G5248](../branch-moments-20261231/slopes83.md) 中的归一化常数分开使用。$E$ 也为奇数，$5\nmid ga$，且 $\gcd(E,a)=1$。$\gcd(t,4N)=8g$ 正好。取两个降次量
$$
      B=4z+1,\qquad M=4\mu=16ga,\qquad 5B=20s-M-3 .
$$
由 $t\ge8,\ t\le2z$，有 $z\ge4$。[G5250](../branch-moments-20261231/upper83.md) 给 $s<B$。

## G5627b　最小奇标号

沿用 G5600 的 $S_k$。它只在 $v\mid k$ 时可能非零。记 $\sigma_n=S_{nv}$。由 G5626，至少有一个奇数 $n$ 使 $\sigma_n\ne0$，否则各频率在平移 $2N$ 下不变。取最小正奇数 $o$ 使 $\sigma_o\ne0$。同阶的本原根互为共轭，故 $o=\gcd(o,8g)$，从而 $o\mid g$。

于是第一个奇标号的 $b$ 次数与行号为
$$
              D=oE\le s<B,\qquad l=ov,\qquad D-4l=oa .
$$
不假定 $o=1$，也不假定 $ov$ 是全部非零幂和中的最小正行。
