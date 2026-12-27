# 一般的分裂重数不等式

## G1709a　每个极点的上界

仍取 G1706 和 G1708 的 $e,j,l$。记 $t_\alpha$ 为 $R_j$ 在 $\alpha$ 的极阶，无极点时记零。对所有点都有
$$
                t_\alpha\le j(a_\alpha+1)-1 ,
$$
因为第一次导数的极阶至多 $a_\alpha$，以后每次至多增 $a_\alpha+1$。若 $g_\alpha=0$，由 (1706) 得 $t_\alpha\le2j\mu_\alpha/(l-1)$。若 $g_\alpha>0$ 且 $\alpha\notin\mathcal S$，当 $\lambda\ge l$ 时用 G1708b 的末式，当 $\lambda=1,2$ 时用 (1708) 的两种情况和 (1706)，同样有
$$
                   t_\alpha\le 2j\mu_\alpha/(l-1).
$$
若 $\alpha\in\mathcal S$，因 $g_\alpha\ge2$，
$$
       a_\alpha+1\le (a_\alpha-g_\alpha)+3(g_\alpha-1).
$$
用 (1706) 则在刚才的极阶上界中多加 $3j(g_\alpha-1)$ 即足够。

## G1709b　全部根的总和

设 $N=\deg P,\ N'=\deg Q$ 且 $N'/N$ 不是整数。令
$$
    T=\sum_{\alpha\in\mathcal S}(g_\alpha-1),\qquad
    \mathcal M=\sum_{P'(\alpha)=0}\mu_\alpha .
$$
由 G1704a 的无穷阶计算，$R_j$ 非零，有
$$
             \boxed{\qquad jN-N'\le
                    3j T+\frac{2j}{l-1}\mathcal M .\qquad}    \tag{1709}
$$
这里 $P'$ 的根按位置求和，根重数已包含在各局部量中。只要 $jN-N'>0$，左边是无穷处的零阶，不能超过所有有限极阶之和。这一引理没有要求端点反演，甚至没有要求轴外是多项式平面。
