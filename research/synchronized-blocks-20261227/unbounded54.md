# 严格增量可以任意大

## G2693a　积分构造

在 G2692 取 $a=1$。任取多项式 $A\ne0$，置
$$
      g=\deg A,\qquad R=1+kg,\qquad
            Q(z)=q_0+c\int_0^z A(v)^k\,dv,\quad c\ne0 .
$$
有 $\deg Q=R$ 且 $\deg P=K=g+tJR$。因此
$$
           L_0=t(1+kK)=t n R,\qquad
                   m=tK=m_s+ntg .                            \tag{2693}
$$
同 G2688b，在每个 $T$ 上有 $nR$ 片的实际盘覆盖，按 $u=Q(z)$ 映到指定的 $n$ 片盘，$l=R$。具体取各自 $|W|\le C$ 的全原像，则前者正是后者在 $Q$ 下的全原像。大参数时二者都包含全部有限分歧，$X=O(|T|^{-1/(nR)})$，$Z$ 在边界为 $W$ 乘固定非零数加趋零量。$P$ 首系数无须为一。

## G2693b　各轴的像与次数

在 $P$ 的任一根 $\alpha$，记 $b=\operatorname{ord}_\alpha P$，有 $e_i=1+kb$，$a_i=j_i=b$，$t_i=1$，由 G2689 同一计算。若 $H(Q(\alpha))=0$，高度为零，$d_i=1,f_i=t$。否则像参数为
$$
                 U=T^t,\quad V=T^{2t}+H(Q(\alpha))T^{-t-k},
$$
因 $\gcd(k,t)=1$ 得 $d_i=t,f_i=1$。所以 $d_c=t$，在 G2670 的数值关系中，增量整数为 $g$，可任意指定。这里所有轴点只在大参数区补入。
