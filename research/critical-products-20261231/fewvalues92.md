# 至多两个有限临界值

## G5970a　先只看简单根

令 $r_\alpha$ 为 $F(t)-\alpha$ 的不同根数，$s_\alpha$ 为其中简单根数。每个简单根至少消耗一次 $t'$ 零阶，故
$$
       \sum_\alpha s_\alpha\le q-1,\qquad
       2r_\alpha\le N+s_\alpha .
$$
在 $F'$ 中，此值的所有根共用去 $N-r_\alpha$ 次。以 $k$ 记 $B$ 的有限临界值数，则
$$
         2(N-1)\ge\sum_\alpha 2(N-r_\alpha)
                         \ge kN-(q-1) .
$$
因 $N\ge2(q+1)$，故 $k\le2$。$q>1$ 使 $k\ge1$。

## G5970b　用一个重数给加权上界

若 $B$ 在 $\alpha$ 有一个局部次数 $a>1$，则每个 $v$ 都满足 $c_\alpha(v)\ge a-\gcd(a,v)\ge a-v$。相加得到
$$
              a r_\alpha\le N+C_\alpha .
$$
这比简单根数的估计更能识别 $a\ge3$。若 $B$ 有两个有限临界值，分别用下标一、二，前面的 $F'$ 阶数还给
$$
                     r_1+r_2\ge N+1 .
$$
后面的证明只需要 $C_1+C_2=q-1$，不要求知道每个分歧参数在哪里。
