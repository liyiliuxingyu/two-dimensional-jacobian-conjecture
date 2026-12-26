# 第三个分母的系数确实非零

## G1948a　小于余因子的剩余类

若 $e_n<h$ 且 $p\nmid e_n$，令
$$
        u_*=h-e_n,\qquad j_*=n+P e_n=q^2 J_n .
$$
由 $e_n\ne v_n$ 且二者模 $q$ 相等，$p\nmid j_*$，故 $C_{j_*}=q B_*$，其中 $B_*=\sum_x A_x\alpha^{j_*x}$。又 $\gcd(u_*,h)=1$，因为 $q\nmid n$。下面有
$$
                    S(Pu_*)B_*\notin q\mathbb Z[\alpha,\beta].
                                                               \tag{1948}
$$

## G1948b　被约化的素数也是分圆阶的因子

不能直接把 (1938) 的 $P$ 换为 $q$ 而不检查基和系数。这里先按 $\beta$ 的幂基在 $\mathbb Z[\alpha]$ 上展开。若 (1948) 不成立，则对每个列差 $H(x)=d(x,z)-d(x,z')$ 有
$$
        \left(\sum_x H(x)\alpha^{Pu_*x}\right)B_*
                                               \in q\mathbb Z[\alpha].
$$
取一个非常数列差，如不存在就违反 $S(Pu_*)\ne0$。两个和都非零。若 $B_z=B_{z'}$，将 $A_x$ 换成 $A_x-B_z$，支集与 $H$ 不交，且 $|H|\le2$。若 $B_z\ne B_{z'}$，则 $|H|\le1$。按 G1938–1939 的范数比较，左侧的归一化范数至多 $p^2/(p-1)<q$。从而 (1948) 成立。
