# 同一低次序列的倒数生成函数

## G4714a　另一个递推

置 $A(t)=\sum_{n\ge1} a_n t^n$。全在有理系数形式幂级数中计算。G4704 等价于
$$
         2tA'-A=t+t(A^2)'-A^2,\qquad
                 2tA'=A+\frac{t}{1-A}.
$$
设 $1/(1-A)=\sum_{n\ge0} b_n t^n$。比较系数得
$$
  b_0=1,\qquad b_n=\sum_{i=1}^{n}a_i b_{n-i},\qquad
                          (2n+1)a_{n+1}=b_n .
$$
所以 $b_n$ 也全部严格为正。

## G4714b　相邻比与权重

定义 $r_i=a_{i+1}/a_i,\ R_n=b_n/b_{n-1}$，均从一开始。对 $1\le i\le n$ 令
$$
                 \pi_n(i)=a_i b_{n-i}/b_n .
$$
总和为一。对 $b_{n+1}$ 的卷积单独取出 $a_1b_n$，余项换指标给
$$
              R_{n+1}=a_1+\sum_{i=1}^n\pi_n(i)r_i,
                    \qquad r_n=\frac{2n-1}{2n+1}R_n .
$$
