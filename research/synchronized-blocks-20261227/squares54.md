# 超过六倍长度的素数受到二次限制

## G2701a　大素数的一组参数

令 $\ell>6P$ 为 $U_0$ 的素因子。由 G2699，$\ell$ 也出现在 $V_0$，因 $v_j<P^2$，两列中都仅有一次。写
$$
        u_i=a\ell,\quad v_j=b\ell,\quad
                         a<Q/6,\qquad b<P/6 .
$$
取 (2699) 的一个符号 $\eta\in\{1,-1\}$，有整数 $h$ 满足
$$
    h\ell=Pa+\eta Qb,\qquad
                  h\ell^2=k_i+\eta(K+1-k_j).
$$
$h$ 不为零，因 $0<a<Q$。当 $\eta=1$ 有 $0<h\ell^2<2P^2Q$，当 $\eta=-1$ 有 $0<|h|\ell^2<P^2Q$。

## G2701b　固定符号和整数至多恢复一个素数

由 $Pa\ell\equiv1\bmod Q,\ Qb\ell\equiv1\bmod P$，
$$
                h\equiv P^2a^2\bmod Q,\qquad
                h\equiv\eta Q^2 b^2\bmod P .                 \tag{2701}
$$
例如把 $h\ell=Pa+\eta Qb$ 乘 $Pa$ 再模 $Q$ 即得第一式。已知 $h,\eta$ 时，这些平方关系各至多给出一个满足上述范围的正整数 $a,b$，因为同一非零平方的两个根互为负数。于是 $\ell$ 也唯一。

因此对实数 $y\ge6P$，
$$
    \#\{\ell>y:\ell\mid U_0\}\le
                          \frac{4P^2Q}{y^2}.                 \tag{2701a}
$$
这里因子四来自和的一段正区间及差的正负两段。一个素数若可取多个符号，任选一个即可。
