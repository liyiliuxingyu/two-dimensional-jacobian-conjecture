# 不指定单条分量的总量复核

## G2064a　合并同一种像的分量

把同一种像上的若干分量相加得到约化曲线 $C$ 时，$P,A,V,D,u,v,\ell,\mathcal R$ 相加。有限处正规化余长相加后还须加上每对不同分量的有限交数。由 G2059 该交数是 $\mathcal Q(C_i,C_j)$。所以 G2061 的 $W_C$ 仍等于 $\mathcal R_C+2\delta_{\rm fin}(C)$。计算 $nD_C$ 时，G1968 也直接适用于分量的并。这两点以后会同时使用。

交换 $X,Y$ 使 $a=mi$，此时 $b=mj-1,\ M=aq$。置 $Z_0=iq,\ V_*=M-Nn-1$。以下 $V_*$ 仅表示远标号总数。由 G325、G326，

|曲线|$u$|$v$|$P$|$A$|$V$|
|---|---|---|---|---|---|
|$\mathscr C_{\mathcal E}$|$n$|$V_*$|$U+n$|$U$|$Z_0$|
|$\mathscr C_{\mathcal B}$|$n(N-1)$|$V_*$|$N(U+n)-n-1$|$NU-1$|$NZ_0-n-1$|

每一行同时满足 $P=A+u=V+\sigma rv$。由 $m Z_0=M$ 还可复核
$$
    B_{\mathscr C_{\mathcal E}}-mP_{\mathscr C_{\mathcal E}}=-1,\qquad
    B_{\mathscr C_{\mathcal B}}-mP_{\mathscr C_{\mathcal B}}=-(n+1)d .
$$
这些差值正好与补入 $\mathcal A$ 或 $(n+1)\mathcal D$ 后的纤维系数相消。

## G2064b　先只展开一个双线性式

对任一类型、任意 $C$ 有
$$
           \mathcal Q(C,\mathscr C_{\mathcal E})+A_C
                          =u_C(NU-1)+\sigma pq\,v_C .          \tag{2064}
$$
代入表中第一行，先用 $A_C=P_C-u_C,\ V_C=P_C-\sigma rv_C$，则 $P_C$ 的系数为 $V_*+Nn-m Z_0+1=0$，余下远支系数为 $\sigma h Z_0=\sigma pq$。第二行给
$$
       \mathcal Q(C,\mathscr C_{\mathcal B})+(n+1)D_C
                    =N\mathcal Q(C,\mathscr C_{\mathcal E})+NA_C .
$$
再用 $S_{\mathcal B,\mathcal E}+\beta=Npq$，得到 (2063)。将两式改用于同一像，再代入 G2062b 也恰好得到 (2061)。这既校验 $\beta$，也校验扣除临界解的重数。
