# 从上层单轴部分恢复下层整数

## G6068a　固定假设与符号

取 [G6038](../critical-products-20261231/singletoquot92.md) 的有限中间层 $W_0$，下层浸入真轴 $C$ 到其像 $\Gamma$ 的正规化为一次。原层有支配 $C$ 的轴，在它的实际组内只有这条标记且无普通标记。设上下横截指数分别为 $e,E>1$，取 $\kappa=e/E$。$\kappa$ 是该盘部分上的投影片数比，由 [G6039](../critical-products-20261231/entirequot92.md) 得到。假设盘部分中不同高度数为 $t>1$。按 [G6044](../critical-products-20261231/prefixcost92.md)，$t\mid a$。

在 [G2296](../mixed-traces-20261227/recover51.md) 的树上沿一条叶路径，依序经过真节点 $1,\ldots,r$。以 $M_i$ 表示当时尚在同一方向的叶数，$M_1=t,\ M_{r+1}=1$。置
$$
 u_i=d_i^{\rm up}/\kappa,\quad H_i=\phi_i^{\rm up}/\kappa,\quad
 D_i=u_i/H_i,\quad B_i=H_i+M_i u_i .
$$
$B_i$ 现指活动片数，区别于 G6065 的截断多项式。

## G6068b　整数和递推

由 [G6041](../critical-products-20261231/childmeet92.md)，$u_i,H_i$ 是正整数。由 [G2295](../mixed-traces-20261227/regularpolygon51.md)、[G2298](../mixed-traces-20261227/nestedcycles51.md) 及 [G2592](../synchronized-blocks-20261227/stabilizer54.md)，$D_i$ 为正整数，
$$
 \begin{gathered}
    \gcd(M_i,D_i)=M_{i+1},\qquad
    H_i+M_{i+1}u_i=B_{i+1},\quad B_{r+1}=E,\\
    H_i-H_{i+1}=M_{i+1}(u_{i+1}-u_i)\quad(i<r).
 \end{gathered}
$$
这里用到了浸入给出的 $j_{\rm stab}=f=1$。深度 $u_i$ 严格增，$H_i$ 严格减，$D_i$ 也严格增。$B_1=N/\kappa$ 为下层这一盘的次数。
