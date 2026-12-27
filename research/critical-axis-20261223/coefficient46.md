# 一个靠近末端的精确赋值

## G1761a　参数可以自由移动

令 $m$ 为任意正奇数，$s,u$ 为正整数，$D=2^u$。定义
$$
 \begin{gathered}
         s-u\ge3,\quad u\ge2,\qquad n=m2^s-D+1,\\
         J_0=\nu_2\binom{5m-1}{m-1},\qquad k=s-u+J_0 .
 \end{gathered}
$$
若 $D\ge10k$，则通用方程的系数满足
$$
                         \boxed{\quad \nu_2(f_n)=k .\quad}     \tag{1761}
$$
本命题没有 $c$、端点或多项式映射的假设。

在 $t=zw^4$ 下作形式留数换元，得
$$
              f_n=[z^n] F(z) W w^{-4n}.
$$
由 G1759，$F W$ 模 $2^{k+1}$ 可取 Laurent 多项式 $\sum_h b_h w^h$，$|h|\le28k$，其模二为 $w^2-w$。这些 $b_h$ 只是本节的系数。每一项都要计算
$$
      [z^n](1+z)^{J-M},\qquad
         J=4D-4+h,\qquad M=m2^{s+2}.
$$
由所给下界有 $0\le J<7D$，故 $n>J$。

## G1761b　把大整数只留在一个二项式中

所求系数为
$$
    \sum_{j=0}^J\binom Jj (-1)^{n-j}\binom{M+n-j-1}{n-j}.
$$
令 $b=D-1+j,\ l=n-j=m2^s-b$。则 $0<b<8D\le2^s$，特别 $l>0$ 且 $\nu_2(l)=\nu_2(b)$。
