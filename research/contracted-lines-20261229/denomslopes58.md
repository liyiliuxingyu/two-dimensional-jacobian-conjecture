# 分母因子只有三种可能的接触阶

## G3216a　固定方向

以下重新用小写 $a,b,c,e$ 记有符号指数，
$$
      X=P^a Q^b,\qquad Y=P^c Q^e,\qquad N=ae-bc>0 .
$$
可交换 $P,Q$ 以使行列式为正。由 $ap+bq=i\tau,\ cp+eq=j\tau$，
$$
                 ja-ic=Nq/\tau>0,\qquad
                 jb-ie=-Np/\tau<0 .                          \tag{3216}
$$
每个 $U$ 的素因子都属于 $M_0$。沿 $P$ 的分量若 $t=\nu(U)>0$，从三个阶同时减去 $a_0$，得到 $0,a+it,c+jt$。因 $a/i>c/j$，最低值至少两项相等只可能
$$
               c<0,\qquad t=-c/j,\qquad a+it>0 .
$$
事实上两条斜线相交时交点高度为 $(ja-ic)/(j-i)>0$，不能是最低值。

## G3216b　另一列可能有两段

沿 $Q$ 则比较 $0,b+it,e+jt$。由 $b/i<e/j$，出现正接触阶时必有 $b<0$。可能性恰限于
$$
 \begin{array}{c|c|c}
   &\nu(U)&\text{三个相对阶}\\ \hline
  \mathrm{I}&t=-b/i&0,\ 0,\ e+jt>0\\
  \mathrm{II}&s=(b-e)/(j-i)&0,\ b+is,\ b+is<0 .
 \end{array}
$$
第二种要求 $e<b$ 且 $s<t$。表中出现的阶必须是正整数。由 (3215a)，在第一种分量上 $E_2$ 至少有完整的 $U$ 阶。在第二种上 $E_2$ 的阶是 $s-1$，而
$$
                   \nu(R)=-b-is=i(t-s)>0                   \tag{3216a}
$$
由 G3214a 及 $D_0(0,1)\ne0$ 得出。
