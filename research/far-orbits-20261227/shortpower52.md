# 远标号上有界次的有理函数何时能给出首值的幂

## G2368a　用两个小整数压低次数

保留 G2351 的归一化首式，令 $\epsilon=aq-bp\ne0$。给定常数 $D,H$。取 $0\le t_1\le Hr$ 为整数，$R\in K_0(z)$ 为分子分母次数至多 $D$ 的有理函数。允许 $R,t_1$ 随 $r$ 变化。若在某个非零远标号 $x$ 上有 $R(x)=c^{t_1}$，则对充分大的 $r$ 必有
$$
             R=A^u B^v,\qquad t_1=-up-vq
                         \quad(u,v\in\mathbb Z).              \tag{2368}
$$
为证，取 $s_0=\lceil\sqrt p\rceil$。将 $0,t_1,\ldots,s_0t_1$ 模 $p$ 的余数分到 $s_0$ 个等长半开区间，有
$$
                  1\le l\le s_0,\quad e=lt_1-hp,\qquad
                  |e|\le p/s_0,\quad |h|=O(\sqrt r).
$$
由 $c^\epsilon=A(x)^b/B(x)^a$ 得
$$
                 R(x)^{l\epsilon} A(x)^{h\epsilon}
                              =(A(x)^b/B(x)^a)^e .
$$

## G2368b　这次等式必须恒成立

两边清分母后的次数为 $O(\sqrt r)$，而由 G2355b，$x$ 在 $K_0$ 上的次数至少为正常数乘 $r/\log r$。故这是一条关于 $z$ 的恒等式。于是 $R$ 的有限非零阶只能在 $A,B$ 的根上，且同一多项式各根处的阶数相同，因为根单且两组不交。记相应的阶为 $u,v$，则 $R=\xi A^u B^v$，其中 $\xi^{l\epsilon}=1$。代回 $x$ 得 $c^{t_1+up+vq}=\xi$。由 G2354，$c$ 不是单位根，故指数为零且 $\xi=1$。
