# 候选局部组的两个整数条件

## G2651a　不需要列出全部置换

令 $h=k/t$，由 G2294 是正整数，且候选一侧有 $\beta=d_c/p$。则 G2649、G2650 及自然标号纤维等大给出
$$
 \boxed{\begin{gathered}
         \beta=h r,\quad L_0=nh r\,l,\quad
                      m\equiv Jt k\pmod{n h},\\
         \gcd(r,n)=1,\quad l=M/n\in\mathbb Z_{>0}.
 \end{gathered}}                                               \tag{2651}
$$
确实 $K=m/\beta$，故 $rK=m/h$。其中 $Jt k$ 恰为指定单轴组自己的 G2141 整数 $m_s=a_s f k$，此处 $a_s=jt$ 表示该轴的源开根数。特别 $m,m_s$ 同余，而两组的 $L_0$ 都被 $n h$ 整除。

## G2651b　边界圈数

候选块有 $b=\gcd(M,K)=\gcd(L_0,m)/\beta$ 个边界圈，每圈次数 $M/b$，由 G2647。因 $\gcd(n,K)=1$，还得到
$$
                       b\mid l,\qquad\gcd(b,n)=1,\qquad
                         n\mid L_0/\gcd(L_0,m).
$$
在 G2418a 中逐条经线所需的整组轮换分拆也无条件适用，只要候选确属上述实际块。该分拆仍使用纤维大小 $l$。

若同一候选块承担若干互异的此类核，所有 $n$ 两两互素。以其乘积代替一个 $n$，仍得到乘积整除 $M/b$ 且与 $b$ 互素。
