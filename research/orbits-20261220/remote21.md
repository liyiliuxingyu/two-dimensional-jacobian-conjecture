# 伴随曲线的远支与亏格

## G349a　不再需要首项缺口的假设

保留 [G317](../contact-20261220/cover20.md) 的所有方程和两图正则性。记 $N\ge4,\ d(n+1)=N-2,\ m=N-d$，$H=R(L)+L^Nw$，$\Phi(T)=T^N R(1/T)$。在另一图 $L=1/T,\ w=T^mZ-\Phi(T)$。临界直线 $\mathcal D$ 在此图为 $Z=0$，行列式的消失除子为 $n\mathcal D$。另一条直线 $\mathcal A$ 在第一图为 $L=0$。两像分别记 $\mathcal B,\mathcal E$。

采用 [G325](../contact-20261220/ends20.md) 的两种参数和剩余正规化曲线。对每条完备既约分量 $C$ 写 $g_C$ 为亏格，$u_C,v_C$ 为近支和远支的个数，$l_C$ 为到参数线的次数。$A_C,V_C,D_C$ 分别是在有限参数处与 $\mathcal A,\{T=0\},\mathcal D$ 的总交数，按正规化计算。由 (348a) 立刻得
$$
 \begin{aligned}
    C_{\mathcal E}:\quad &(N+1)u_C+2v_C+2g_C-2\le nD_C,\\
    C_{\mathcal B}:\quad &2u_C+2v_C+2g_C-2\le nD_C .
 \end{aligned}                                                \tag{349}
$$
确实两种情形 $b_\infty=u_C+v_C$，而 $l_C$ 分别为 $Nu_C+v_C$ 及 $u_C+v_C$。第二行允许已去掉的临界解有重数 $n+1$。只要剩余分量一般不在 $\mathcal D$ 上，就可以用 G348。

**结论。** 在 $C_{\mathcal E}$ 中，任一分量上都有远支。此处 $t$ 是 $\mathcal E$ 的正规化参数。没有假定 [G327](../contact-20261220/far20.md) 的首项次数 $\lambda\le N$。

**证明。** 先排除只有近支的分量。$w$ 在整张有限曲面正则。近支处令 $t=-\alpha s^N$，$L=\rho/s+O(s^{-2})$，其中 $\alpha=R(0)$。因 $w/s^N\to-\alpha$，比较 $Y(L,w)=Y(0,t)$。差 $Y(L,w)-Y(L,t)$ 提出 $w-t$ 后的商首幂为 $s^{N(q-1)}$。$Y(L,t)-Y(0,t)$ 的最高幂至多为 $s^{Nq-H_Y}$，其中
$$
     H_Y=\min_{l>0,\ [L^lw^j]Y\ne0}(l+N(q-j))\ge Nr+1 .
$$
故 $w-t$ 或恒零，或零阶至少 $H_Y-N>0$，同权项相消只会升高此阶。若所有无穷点都是近支，$w-t$ 在完备曲线上正则且有零点，所以恒零。

若 $w=t$，有限处不可能遇 $\mathcal A$。否则纤维积中该点与已去掉的已知解 $(L,w)=(0,t)$ 相同，而 $F$ 在 $\mathcal A$ 局部可逆，一个邻域只有这一支。这与选取剩余分量矛盾。于是 $A_C=0$。由 [G326](../contact-20261220/balance20.md)，若 $v_C=0$，则 $V_C=u_C,\ D_C=du_C$。代入 (349)，用 $nd=N-2-d$，得
$$
            (d+3)u_C+2g_C\le 2 .
$$
但 $d\ge1,\ u_C\ge1$。故每个分量都有远支。

## G349b　保留可能混合两种支的恒等式

在 $C_{\mathcal E}$ 上，若 $w=t$ 恒成立，由 $A_C=0$ 和 (326a) 有 $u_C\ge r v_C$。在远支上这要求 (325) 对应的 $u=w/t$ 首系数恰为一，即 $A(k)=A(0),\ B(k)=B(0)$ 同时成立，$k\ne0$。 这里的 $A,B$ 是 (317b) 的两个一元首式。它们的归一化非常数部分在零都至少 $\lambda$ 阶。不同远支有不同的 $k$。由 G328b 对近支数的限制，得到
$$
 \begin{gathered}
             v_C\ge1,\qquad r v_C\le u_C,\qquad
      Nu_C+1\le\lambda,\qquad \lambda+v_C\le\min(a,b),\\
        (d+3)u_C+2g_C-2\le(nmr+n-2)v_C .                    \tag{349a}
 \end{gathered}
$$
最后一式仍由 (349) 和 $D_C=du_C+(mr+1)v_C$。这些式子把所有满足恒等式的分量作为一个集合时，前三个次数限制也成立，只需将 $u_C,v_C$ 换成该集合上的各自总和。不同近支的 $\rho^N$ 不同，故同时消去同一个最小权多项式时只计一次其可用根数。

还由 G327a 的二项式比较有 $\max(a,b)\ge2\lambda$。因而
$$
             Nn+1=a+b\ge3\lambda+v_C\ge(3Nr+1)v_C+3 .
$$
特别 $n\le3r$ 时完全没有这种分量。这里的 $r$ 是 (317) 的正整数权参数。对任意 $n$，没有这种恒等式的分量都满足
$$
        v_C\ \ge\ \big(\max(H_X,H_Y)-N\big)u_C,\qquad
         l_C\ \ge\ \max(H_X,H_Y)u_C .                         \tag{349b}
$$
只需分别用两个目标估计近支上的零阶，在远支上 $w-t$ 至多一阶极。$n\le3r$ 时相加得 $n\max(H_X,H_Y)\le M-1$。这时即使 $\lambda>N$，也不必先证明最小权唯一。

## G349c　临界像上仍有的区别

在 $C_{\mathcal B}$ 中，对 $w+\Phi(t)$ 不恒零的分量有
$$
               N v_C\ge(\max(H_X,H_Y)-N)u_C .
$$
这里有限处仍无极，近支上用 $L_*=1/t$ 替代零，比较两项之差时只需要上界，远支的极阶至多 $N$。若 $v_C=0$，则 $w=-\Phi(t)$ 恒成立。它允许 $A_C>0$，因为已知解在 $\mathcal D$ 上，局部逆不再给出 G349a 的排除。此时 (349) 给
$$
                 2u_C+2g_C-2\le nd(A_C+u_C) .
$$
因此目前不能由同一数值矛盾同时处理两条像。G328a 的单位根命题仍可直接处理这一侧最小权唯一的情况。本章没有把远支存在误用为有多条近支，也未假设剩余曲线是整的。
