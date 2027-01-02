# 全部分裂处的余类只用整数即可给出

## G7291a　为整数对作一次换基

取 $A',B'$ 满足 $f A'-W B'=1$。写
$$
       M=A'D-B'J=(D+B'H)/f,\qquad
       M_0=A'\mu_0-B'J_0=(\mu_0+B'H)/f .
$$
从 $(D,J)$ 到 $(H,M)$ 的行列式为一，对零方向也有 $H=\mu_0 W-fJ_0$。所以
$$
     \gcd(H,M)=\Gamma,\qquad
     \gcd(H,M_0)=\Gamma_0,\qquad
     \gcd(H,\mu_i)=\Gamma_i\quad(i\ge1).
$$
即使 $W=0$，此时 $f=1$，换基仍合法。首分裂处的 $W=p-f$ 和 G7270 的 $p$ 相差 $f$，两种贝祖换基给相同余类。

## G7291b　局部公共因数

考虑模 $H$ 的 $t+2$ 个数
$$
                     -M,\quad M_0,\quad \mu_1,\ldots,\mu_t .
$$
其和严格为零。它们连同 $H$ 的公因数为
$$
           \eta=\gcd(\Gamma,\mu_1,\ldots,\mu_t)
                      =\gcd(\Gamma,\Gamma_0,\ldots,\Gamma_t) .
$$
这里 $M-M_0=\sum_i\mu_i$。因此 $\eta$ 也整除 $\mu_0$。若 $d>1$ 且 $\eta=\Gamma$，由 G7254 的 $D\mid\ell J$ 得 $D/\Gamma\mid\ell$，从而 $D\mid\ell\mu_j$ 对全部实际根成立，矛盾。故
$$
                        d>1\ \Longrightarrow\ \eta<\Gamma .
$$
这个严格下降用到了雅可比恒等式。以上各余类等式本身只用平衡盘的整数数据。
