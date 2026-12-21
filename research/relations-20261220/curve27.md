# 从一个最高增长组读出代数关系

## G519a　两个次数和一条终式曲线

续用 G518，固定 $d=Np-Mq=1$。取 $U,V,H$ 的不可约关系
$$
                      \mathcal P(U,V,H)=0 .
$$
在 $\mathbb C[u,v,w]$ 中核为高度一素理想，故一个不可约多项式即生成该理想。由 Gauss 引理及三对代数无关性，
$$
               \deg_w\mathcal P=n,\qquad
               \deg_v\mathcal P=a_0,\qquad
               \deg_u\mathcal P=b_0 .
$$
这里的次数属于中间域 $F$，不乘 $h$。只取权重 $(q,p,1)$ 的最高齐次部 $\mathcal P_*$，记 $J(X,Y)=\mathcal P_*(X,Y,1)$。给定两个指数后第三个指数由权次数唯一决定，所以 $J\ne0$。

取任一 $\lambda>0$ 的极组，要求 $t^\lambda H$ 有系数极限，允许常数项与 G507b 记的局部商不同。至少最大增长组满足这一要求。按 G505，该极限为次数 $m$ 的多项式，记为 $W(z)$。若 G510c 成立，全部极组均可用，且连常数项也由局部商给出。此时或只在当前组上，代入最高权得
$$
   J(X(z),Y(z))=0,\qquad
            X=\Phi/W^q,\qquad Y=\Psi/W^p .                     \tag{519}
$$
$X,Y$ 都非常值，因 $\Phi,\Psi$ 根单纯，次数分别为 $qm,pm$，而 $p,q>1$。

令 $\delta=[\mathbb C(z):\mathbb C(X,Y)]$。记 $s_\Phi,s_\Psi$ 为 $W$ 分别与 $\Phi,\Psi$ 的不同公共根数。两组互斥，$s_\Phi+s_\Psi\le m$。按分式次数计算有
$$
     a=\frac{qm-s_\Phi}{\delta}\le a_0,\qquad
     b=\frac{pm-s_\Psi}{\delta}\le b_0 .                        \tag{519a}
$$
因为 $a$ 就是 $Y$ 对 $\mathbb C(X)$ 的次数，$b$ 同理。不同根组可能映到同一曲线。这里没有将它们在 $J$ 中的次数简单相加。

## G519b　一个同时带三种分支值的比值

置 $S=p+q$。由 G492 的终式恒等式，
$$
       \lambda(q\Phi\Psi'-p\Psi\Phi')=-1.
$$
考虑
$$
                   G=\frac{Y^q}{X^p}=\frac{\Psi^q}{\Phi^p},
       \qquad       \frac{G'}{G}=-\frac1{\lambda\Phi\Psi}.
$$
它的次数为 $pqm$，零点的重数全为 $q$，极点的重数全为 $p$。所有其他有限点都不分歧。在 $z=\infty$，$G$ 趋向非零有限常数 $g_*$，且
$$
                         \operatorname{ord}_\infty(G-g_*)=Sm-1 .
                                                               \tag{519b}
$$
这里把 $G'/G$ 在无穷处的 $z^{-Sm}$ 首项积分即可。因此在 $0,\infty$ 两个值以外，恰好一个点分歧。

若 $a_0<q$ 或 $b_0<p$，还可直接排除 $W$ 有与两终式都不同的根。若这种根的重数为 $l$，则 $X,Y$ 的极阶是 $ql,pl$。限制到 $\mathbb C(X,Y)$ 的同一点，两个极阶同时除以一个分歧指数 $e$，该指数整除 $l$。所以 $X$ 在该域的次数至少 $q$，$Y$ 至少 $p$，与 (519a) 矛盾。下章会加强这一项。
