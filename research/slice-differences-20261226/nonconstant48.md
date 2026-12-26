# 只保留第二个坐标的非常数系数

## G2005a　先取系数，再模素数

取 G2004 的 $n$。把 (1942) 乘以 $B(\beta^{-n})$，按 $1,\beta,\ldots,\beta^{q-2}$ 在 $\mathbb Q(\alpha)$ 上展开，舍去常数坐标。逐项考察剩余向量。

- 若 $q\mid j,\ p\nmid u$，则 $Pu\equiv n\bmod q$。因 $C_j\in\mathbb Q(\alpha)$，由 (2003) 的共轭知整项在 $\mathbb Q(\alpha)$ 中，精确消失。无需估计分母中的 $q$ 阶。
- 若 $q\mid j,\ p\mid u$，则 $q\nmid u,\ p\nmid j$，且 $q\mid C_j$。此时 $q^2\nmid j$，否则 $h-u=e_n$，因为 $0<h-u<h<q^2$，与 (2004) 冲突。所以此项的坐标在 $q$ 处整。
- 若 $q\nmid j$，则只保留 $p\mid j$ 的项。其中恰有一个 $u=qw$，满足 $1\le w<p,\ Pqw\equiv n\bmod p$。其余各项在 $q$ 处整。该例外项为
$$
                -\frac p{qw j}R(\alpha^n)
                                B(\beta^n)B(\beta^{-n}).
$$

乘 $q$ 再模 $q$，最后一项的非常数坐标必为零。标量 $-p/(wj)$ 是单位，$R(\alpha^n)$ 模 $q$ 非零，而两个 $B$ 的乘积的各坐标属于 $\mathbb Z$。所以该乘积的非常数坐标均被 $q$ 整除。这一步没有除以可能是零因子的 $R(\alpha^n)$，只用到非零向量乘域中的非零标量仍非零。

## G2005b　从同余恢复精确的自相关

由自同构得到 $B(\beta)B(\beta^{-1})$ 模 $q$ 也为常数。将其写为 $\sum_{k=0}^{q-1} b_k\beta^k$，其中 $b_k$ 是 $Y$ 中有序差为 $k$ 的对数。按 $\Phi_q$ 展开，非常数坐标为 $b_k-b_{q-1}$，$1\le k\le q-2$。由于 $0\le b_k\le b<q$，得到所有非零差的对数在整数中相等。

故 $B(\beta)B(\beta^{-1})=b_0-b_{q-1}$ 是非零有理数。非零性也由 $Y$ 非空且非全体及 $\Phi_q$ 的不可约性直接得到。由 (2003) 推出
$$
           \mathcal D(\alpha,\beta)=H(\alpha)B(\beta),
                  \qquad H(\alpha)\in\mathbb Q(\alpha)^\times. \tag{2005}
$$
