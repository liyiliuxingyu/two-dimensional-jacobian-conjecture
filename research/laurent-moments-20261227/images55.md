# 可以准确写出每条轴像

## G2759a　在子方向上取值

由 (2744) 得到另一表示，令 $c_j$ 为该式中 $H'=1$ 的系数，
$$
       L_S(t)=\sum_{j=0}^N c_j t^{qj-p} B^{(j)}(S-t^q) .
$$
因此在 $t^q=S-\alpha$，$V=t^{-p}P_\alpha(t^q)$，其中
$$
             P_\alpha(u)=\sum_{j=m_\alpha}^N
                          c_j B^{(j)}(\alpha) u^j .
$$
其次数为 $N$，原点零阶恰为 $m_\alpha$。于是每条候选像都有多项式参数
$$
       \boxed{\qquad S=\alpha+t^q,\qquad
                         V=t^{-p} P_\alpha(t^q).\qquad}       \tag{2759}
$$
因 $q m_\alpha-p=p(q l_\alpha-1)>0$，在零点取值为零。

## G2759b　双有理性与不同像

由 $\gcd(p,q)=1$，在函数域中从 $S,V$ 恢复 $t^q,t^p$ 就能恢复 $t$，所以参数双有理。固定一般 $S$ 时，同一 $\alpha$ 所对应的 $q$ 个 $V$ 值互异，且
$$
                  V^q=(S-\alpha)^{-p}P_\alpha(S-\alpha)^q .
$$
右边是多项式，只有一个有限根的重数不被 $q$ 整除，正是 $\alpha$。故不同 $\alpha$ 得到不同的曲线，两两只可能在有限多个 $S$ 处相遇。一般 $S$ 上每个有限分歧值只含 $L_S$ 的一个分歧点。
