# 负后继给出分母的下界

## G3044a　逐个负根

设 $i$ 是 G3005 的实际负后继。记 $c_i=f$ 若 $i=0$，其他取一。置
$$
 m=M_i,\quad F=-J_i,\quad
      \varphi=\gcd(F,m),\quad a=m/\varphi,\quad b=F/\varphi.
$$
有
$$
            W=jm+c_i F=\varphi(ja+c_i b),\qquad \gcd(j,c_i)=1 .
$$
由 $\lambda\mid\varphi$，$e_N=\operatorname{den}(j\lambda/W)$ 必被 $\operatorname{den}(j\varphi/W)$ 整除。因此
$$
     \boxed{\quad
          \frac{ja+c_i b}{\gcd(j,b)}\mid e_N,
                         \qquad a+c_i\le e_N .\quad}           \tag{3044}
$$
第二式因为左侧的分子两个正项除以公因数后仍各自为正整数倍。并有 $u_0(m/\lambda)<e_N$，故 $u_0<e_N$。

## G3044b　没有真分歧的情况

由 G2999，此时 $a=b=1$，所以
$$
                   j+c_i\mid e_N,\qquad m=W/(j+c_i).
$$
另一方面若 $b=1$，则 $F\mid m$，已强制 $a=b=1$。因此每个负后继只有两种情形，或一张无分歧标记，或切口次数 $b\ge2$ 且后面至少一条真分歧轴。若 G3035 的公因数 $g>1$，则 $s=v$，且由 G3040，所有负后继的 $b$ 都被 $g$ 整除，必属后一种。此时 $L=0$ 也不可能，因为 G3017 已给普通单零。
