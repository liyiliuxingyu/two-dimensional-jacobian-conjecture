# 新分裂的指数必须移动分母

## G3027a　一次分裂完成余下全部正段

记正段 $A$ 的下一次分裂为 $N$，指数为 $\nu$。由 G3024，$B_A\mid B_{A_i}$。按每个正后继的 (3026) 求和，得到
$$
 \begin{aligned}
   \frac{P_*}{a_A(\nu)}
     &\le \sum_{J_i>0}\frac{J_i}{a_{A_i}(\nu)}\le K_A\le P_*<J,\\
   K_A&=P_*\quad\Longleftrightarrow\quad
                \nu_A=\nu\quad\Longleftrightarrow\quad
                        b_>(\nu)\mid B_A .
 \end{aligned}                                                  \tag{3027}
$$
第一个等价用 G3026a，各正后继的上界须同时达到，沿路径分裂指数又严格增大。第二个用 G3025。负后继及直接终式的正后继都有 $b_>(\nu)\mid B_{A_i}$。若 $K_A<P_*$，则某正后继必严格不满足这一整除。若 $a_A(\nu)>1$ 且存在一个直接终式正后继，最左边的不等式严格。

## G3027b　子树深度

每个真分裂使 $\operatorname{lcm}(B_A,b_>(\nu))$ 在加入 $\operatorname{den}(\nu)$ 时严格增加。因为该最小公倍数整除 $\lambda_N$，而 $\lambda_N\nu$ 不是整数。不同节点若在同一路径上，其指数严格不同。于是对任一正段 $A$，其下每条路径的真分裂数，含本段的真分裂，至多为
$$
                     \Omega_{\rm pf}\big(a_A(\nu_0)\big),
$$
其中 $\Omega_{\rm pf}$ 计带重数的素因子个数，且 $\Omega_{\rm pf}(1)=0$。证明时在整条路径固定 $B_A$，按指数从大到小加入所有高于 $\nu_0$ 的分母。即使加入时混入其他路径的项，当前节点的严格增长仍由 (3018) 保证。
