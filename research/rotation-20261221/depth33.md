# 一条路径消耗严格的真因子

## G781a　水平支撑的两个除数

对任一非终点 $v$，记 $j_v=B\eta_v$，按 (777) 这是 $\mathcal J$ 的元素。置
$$
    D_v=\operatorname{lcm}_{j\in\mathcal J,\ j\ge j_v}
                        \operatorname{den}(j/B),\qquad
    D_v^+=\operatorname{lcm}_{j\in\mathcal J,\ j> j_v}
                        \operatorname{den}(j/B) .
$$
则
$$
       D_v\mid \gcd(n,B/h_\chi),\qquad
       D_v^+\mid k_i\quad(\text{每个根}),\qquad
                    D_v^+\mid D_v,\quad D_v^+<D_v .           \tag{781}
$$
第二个结论就是 (777)。$D_v$ 是 $D_v^+$ 和 $\operatorname{den}(\eta_v)$ 的最小公倍数，因而整除 $n$。所有指数的对应最小公倍数是 $B/h_\chi$，由 G727 的定义及 $SB\in\mathcal J$、$\gcd(p,q)=1$ 得到。若 $D_v=D_v^+$，则每个 $\eta_v k_i$ 都是整数，违反 G773。

## G781b　深度限制

若继续分离且下一图 $w$ 仍为非终点，则 $j_w>j_v$，所以
$$
                        D_w\mid D_v^+ .
$$
每条路径上的 $D_v$ 严格按整除下降到至少二。令 $\Omega(m)$ 是正整数 $m$ 按重数计的素因子数。则
$$
     \boxed{\quad \text{一条路径的非终点数}
                          \le\Omega(B/h_\chi).\quad}         \tag{781a}
$$
实际上整棵树中不同的 $j_v$ 的数目也满足这一界，因为任意两个不同的指数都服从同样的除数关系，即使在不同底值上。

若某处分拆的各重数的最大公因数为一，则 $D_v^+=1$，所有必须继续的子簇都直接成为终点。尤其当 $B/h_\chi$ 是素数时，首次之后便没有非终点。$\Omega$ 的界不限制不同首根的个数。
