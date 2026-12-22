# 对称端点在无穷轴的首个奇次

## G1700a　两组次数必须同时记下

以下回到 [G1399](../heights-20261222/contrast41.md) 的完整输入，固定 $\eta=1$，允许 $r_0=0$。写
$$
 \begin{gathered}
 B=2c,\quad k=B-1,\quad e=k-1,\quad N=Bq,\quad N'=Bp,\qquad
 \tau=L+cr_0,\quad d=2\tau-r_0,\\
 \{qL,pL\}=\{Ad-\tau,Cd\},\qquad
 c=A+C+1,\quad A\ge2,\quad C\ge1 .
 \end{gathered}                                                 \tag{1700}
$$
如 [G861](../single-20261221/two35.md)，$p>q>1$ 互素。本节 $e$ 是横向分歧指数，与前面的三进指数无关。设 $Z=R+R^{-1},\ W=R-R^{-1}$。在 $R=1$ 附近用 $s=W$ 作横坐标，$Z=\sqrt{4+s^2}$ 取常数项二。则
$$
                 J_{x,s}(U,V)=\kappa_0 s^{e-1}/Z .             \tag{1700a}
$$
首项 $P(x)=U(x,0),\ Q(x)=V(x,0)$ 次数正好为 $N,N'$。这里零为 $s$ 的值，非 $R$ 的值。

## G1700b　取到首个奇数

反演 $R\mapsto1/R$ 正是 $s\mapsto-s$。[G1399b](../heights-20261222/contrast41.md) 保证 $U$ 的奇部不为零。取两目标中首次出现非零奇次的下标 $\ell$。写 $U_j=[s^j]U,\ V_j=[s^j]V$。在 (1700a) 取第 $\ell-1$ 次，右侧只有奇次，左边给
$$
                  P' V_\ell=Q' U_\ell .                       \tag{1700b}
$$
因而二者都恰在这一次非零。另记 $a$ 为 [G1400](../heights-20261222/antisym41.md) 的两个端点首次不同的层数。这是将 $R$ 取到极点并同时伸缩 $x$ 所得的次数，同无穷轴上的 $\ell$ 不同。由 G1406，$a$ 对两个目标也相同。
