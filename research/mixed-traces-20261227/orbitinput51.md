# 一个同时约束多条轴的整数

## G2290a　整除假设

回到 G2141 的实际局部组，第 $i$ 条轴的截断记为 $P_i(\rho)$，$X=\rho^{a_i}$。其不同旋转截断数是
$$
        t_i=a_i/j_i,\qquad
        j_i=\gcd(a_i,\operatorname{supp}P_i).
$$
轴像上 $U$ 的次数为 $d_i$，轴到像的次数为 $f_i$，换底后一条末线的次数 $D_i=j_i f_i d_i$。以下假定有正整数 $B_0$ 满足
$$
        d_i\mid B_0,\qquad B_0\mid f_i d_i\qquad(\text{每个 }i).
                                                               \tag{2290}
$$
例如各像次数相同就可取该次数，不要求像相同。记
$$
       A=g/B_0,\quad c=B_0/\gcd(B_0,pL_0),\qquad
       g=\gcd_i D_i,\quad N_0=qpL_0/g .
$$
这里 $q$ 是 $a_i$ 的任一公倍数。$A$ 为正整数，$A N_0=qpL_0/B_0$ 也是整数，故 $c\mid q$。

## G2290b　每次真分裂均有额外整除

在任意真分裂点 $v$，有
$$
                        A\Phi(v)\mid d(v).                    \tag{2290a}
$$
由 G2286，至少一条下方轴在 $V$ 的 $S^{-1-d/(g\phi)}$ 处有非零系数，其中 $\phi=\Phi(v)$。该轴像的系数来自 $S^{-1/d_i}$ 的整数幂，故 $d_i d/(g\phi)$ 是整数。用 $d_i\mid B_0$ 即得。这里只用到至少有一条轴在该阶有非零项，没有用同像假设。
