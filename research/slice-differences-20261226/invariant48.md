# 第一个方向的恒等式

## G2003a　选取第 $q$ 行

取 (1942) 的 $n=q$。所有 $q\mid u$ 项均在 $\mathbb Q(\alpha)$ 内。若 $q\nmid u$，则 $q\nmid j$，只保留 $p\mid j$ 的那些项。此时 $Pu\equiv q\bmod p$，并且 $j\equiv-Pu\bmod q$，故
$$
            S(Pu) C_j
               =-p\,\sigma_u\big(\mathcal D(\alpha^q,\beta)
                                        B(\beta^{-1})\big),
$$
其中 $\sigma_u$ 固定 $\alpha$ 并将 $\beta$ 送往 $\beta^{Pu}$。这些分母 $uj$ 恰为 G1998b 的 $(d,t)=(q,p)$ 一组。由 G2002a，括号内的数属于 $\mathbb Q(\alpha)$。再只对 $\alpha$ 作一次自同构，由整数基得
$$
          K(\alpha):=\mathcal D(\alpha,\beta)B(\beta^{-1})
                             \in\mathbb Z[\alpha].             \tag{2003}
$$

## G2003b　行和不同时被整除

由 G1933b，$\mathcal D(\alpha,\beta)\ne0$。按 G2002a 的基展开，系数为四个整数的带符号和，各自绝对值至多四，故模 $q$ 不为零。另一方面 $\beta-1$ 在 $\mathcal O/q\mathcal O$ 中为幂零元，因为 $\Phi_q(Z)\equiv(Z-1)^{q-1}$。于是 $B(\beta^{-1})$ 为单位，其常数值 $B(1)=b$ 满足 $1\le b<q$。

由此 $K(\alpha)$ 模 $q$ 非零。它已与 $\beta$ 无关，故在模 $q$ 后再令 $\beta=1$，仍非零，得到
$$
                0\ne K(\alpha)\equiv b R(\alpha)
                              \pmod {q\mathbb Z[\alpha]} .
$$
同理只要 $p\nmid n$，$R(\alpha^n)$ 模 $q$ 非零。注意这种代入一般不能对任意非零剩余类保持非零。
