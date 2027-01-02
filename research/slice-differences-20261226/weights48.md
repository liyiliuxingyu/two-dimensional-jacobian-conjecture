# 把最大的两个分母放在同一行

## G1946a　记号和一张清单

以下均取 G1944 的两个非平凡集合，设 $q\le s<\min(h,P)$。只看 $1\le n\le s$ 且 $\gcd(n,h)=1$ 的行。置 $M=q^2$，令
$$
 \begin{gathered}
 E\equiv-P^{-1}\pmod M,\qquad e_n\equiv nE\pmod M,\qquad
 v_n\equiv -n/P\pmod h,\\
                 w_n\equiv n/(Pq)\pmod p ,
 \end{gathered}
$$
各取最小正代表。记 $L_n=(v_n-e_n)/q$。由 G1944b 不可能有 $v_n=e_n$，故 $-q<L_n<p$ 且 $L_n\ne0$。

按 (1942)，$j=n+P(h-u)$。记 $S(i)=\widehat d(i)$。把 (1942) 乘以 $n q$。以下是其中两项在模 $q$ 时的值。
$$
 \begin{array}{c|c}
       \text{下标}&\text{约化后的项}\\ \hline
       u=h-v_n & L_n^{-1}S(n) C_0\\
       u=q w_n & w_n^{-1}S(Pq w_n) C_{n-Pq w_n}
 \end{array}                                                     \tag{1946}
$$

## G1946b　复核分母和权

第一行的 $j$ 是 $h$ 的倍数。由 $j=n+P e_n+P q L_n$，有 $j/q\equiv P L_n\pmod q$，且 $u\equiv n/P\pmod q$。故权为 $1/L_n$。第二行的 $j$ 被 $p$ 整除而不被 $q$ 整除，并且 $j\equiv n\bmod q$。在 $q\mid u$ 的项中只有这一项的 $C_j$ 可能非零。
