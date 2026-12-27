# 消去中间的开根系数

## G1208a　三角方程

令 $R_\ell=[y^{B-\ell}]Z(t,y+\xi)$。由 G1189a 的局部宽度证明，$F^2\mid R_\ell$ 对 $\ell\ge u+2$ 成立。对 $2\le\ell\le u+1$ 记 $Y_\ell=R_\ell/(F(B\xi)^\ell)\cdot\xi^u\bmod F$。取 $z_j=(j-1)/B$，则
$$
 P_j=\sum_{\ell=2}^{\min(j,u+1)}
        \frac{z_j\binom{z_j-1}{j-\ell}}{\binom{z_j}j}Y_\ell
                             \quad(2\le j\le u+2).             \tag{1208}
$$
展开中只可用一个降次至少二的项，其余来自 $R_1=B\xi$。各主对角系数非零，所以从 $P_2,\ldots,P_{u+1}$ 可唯一算出 $P_{u+2}$。

## G1208b　再次使用微分方程

G1190 中 $u\ge3$ 的去高次论证仍成立，直接用非零的 $J_2$ 代替 $H^2$，因 $2h+1<M$。取 $\nu=c+1/u$，得
$$
   J_{u+2}=F'LJ_2-F(LJ_2)'/\nu+m FJ_2
$$
其中 $m$ 是常数。由 $J_2=\xi^2-F w\xi^{2-u}$，读出
$$
             P_{u+2}=-v-w-\frac{L'+2p_0-w}{\nu}+m .
$$
因此 (1208) 的末项减去此式，得到常系数关系
$$
                 A p_0+C v+W w+U v_3+\eta=0\pmod F .          \tag{1208a}
$$
$\eta$ 只含常数参数，以下 $A,C,W,U$ 指差式的四个系数。
