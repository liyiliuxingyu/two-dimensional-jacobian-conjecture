# 只需最后一次公因数下降

## G5636a　此前的指数生成哪个子域

若 $E$ 和 $P$ 所有非零项的指数有公因数 $h>1$，则 G5635 的两个阶均被 $h$ 整除，因而 $h\mid2$，与 $E$ 奇冲突。若 $\gcd(E,\mu)=1$，则 $\operatorname{lcm}(E,M)=EM>B+2$，G5631 已经排除。

余下有最小的 $L>\mu$ 使 $E$ 与截至 $X^L$ 的非零指数最大公因数变成一。写
$$
 P_*(X)=\sum_{k<L}p_k X^k,\qquad
 h=\gcd(E,\{k<L:p_k\ne0\}),\qquad d=E/h .
$$
于是 $h>1,\ h\mid\mu,\ \gcd(h,L)=1$。

## G5636b　取所有不同的旋转

记 $P_1=P_*, P_2,\ldots,P_d$ 为 $P_*(\zeta X)$ 的全部不同值，$\zeta^E=1$。稳定子恰为 $\mu_h$，故计数是 $d$。置
$$
              H(X,Y)=\prod_{\nu=1}^d (Y-P_\nu(X)) .
$$
各系数在全部旋转下不变，属于 $\mathbb C[X^E]$。代入 $P$ 后，第一因子阶为 $L$，其余各因子阶是 $\mu$ 与 $L-1$ 之间的 $h$ 的倍数。因此
$$
          \operatorname{ord}_X H(X,P)\equiv L\bmod h .
$$
这里 $P$ 只需是形式级数。$d=1$ 时也成立，积只有第一因子。
