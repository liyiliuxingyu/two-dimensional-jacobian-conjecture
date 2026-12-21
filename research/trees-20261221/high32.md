# 任意高重底值必有分叉

## G721a　次数的最大公因数

恢复 G716 的一般 Keller 归约。对有限 $b$ 令 $g_b=\gcd(B_t,a_b)$，对无穷令 $g_\infty=\gcd(B_t,\deg P)$。由 (717)、(718)，树上的 $p_j=N\alpha_j$ 是正整数标号，虚拟父结点标号为 $N$。有
$$
             \gcd(N,p_o)=\gcd(N,N D_b)=q g_b .
$$
若 $Q_b$ 已光滑，约定的吹起给 $T_b=N$，且所有 $u_i=N$。因此在 $b\in\Gamma$ 处 $Q_b$ 不可能光滑，因为必有一个新增分量 $u_i=1$，而 $N=qB_t>1$。于是可用 (720)，且在每个这样的 $b$，树中确有标号一。

从而不论中间域的次数，也不论高重根是否唯一，总有
$$
 \begin{aligned}
   T_b&\le q g_b,\qquad T_b\equiv qg_b\pmod2 ,\\
   b\in\Gamma\quad&\Longrightarrow\quad
     \boxed{\quad q(a_b-B_t+S_b)
                    \ \ge\ n_b+l_b+qg_b-2 .\quad}            \tag{721}
 \end{aligned}
$$
第一行的光滑情形用 (718) 得 $D_b$ 为整数。特别在任一高重根上 $T_b\le2-qg_b\le0$，所以 G719 的正值情形被排除。若 $qg_b>2$，还必须是严格负值。若 $qg_b=2$ 且取等，则首次分叉点标号为二，后接两个权二的单点。

## G721b　不应抹去的项

(721) 等价于树上带一的条件给出的界，其中 $l_b$ 按新加的直线条数计，$n_b$ 按 $V$ 极阶计，$S_b$ 是 $H$ 未必存在时按 (661a) 得到的真轴权。没有把三者都当作不同几何点的数目。第一行与第二行还给出
$$
                  q(a_b-B_t+S_b)-n_b-l_b-qg_b+2
                              \in 2\mathbb Z_{\ge0}
                                      \qquad(b\in\Gamma).
$$
当 $qg_b>1$ 取等时，(720) 给出了首次分叉和其后至少一条链的结构约束。这不保证所有原源极组都来自这条链。
