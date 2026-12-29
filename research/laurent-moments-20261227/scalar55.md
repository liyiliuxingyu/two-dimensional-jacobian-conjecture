# 只剩一个方向时的常微分方程

## G2748a　齐次取项也是充分的

合并 G2746、G2747。若 $f\ge2$ 且有有限搭配，则平移后
$$
        U=c X^{-A}z^f+h X^b z^g,\qquad c h\ne0,\quad
                                g=0\ \text{或}\ 1 ,
$$
因为 $F$ 的根重数至少二，$G$ 在公共根必须单零。作 $z=X^D w$，令
$$
 \begin{gathered}
   D=(A+b)/(f-g)>0,\quad T=-A+fD=b+gD>0,\\
   N=d+D-T,\qquad \kappa=N/T,\qquad H=cw^f+hw^g .
 \end{gathered}
$$
于是 $U=X^T H$。只需检查 $V$ 的 $X^N$ 项 $X^N K(w)$，它必须满足
$$
                  H K'-\kappa H' K=\gamma/T .                 \tag{2748}
$$
反向若有多项式 $K$，把 $w=X^{-D}z$ 代回，还需检查 $N-Dj$ 对各非零幂 $w^j$ 为整数。下文的构造都满足这一点。

## G2748b　原式与次数

对于 $K$ 的任一项 $k_jw^j$，(2748) 的左侧给
$$
             h(j-\kappa g)k_j w^{j+g-1}
                  +c(j-\kappa f)k_j w^{j+f-1}.
$$
若 $K$ 次数为 $k$，最高候选幂为 $k+f-1>0$，故 $k=f\kappa$。只需保留 $j\equiv1-g\bmod(f-g)$ 的项，因为其他剩余类不能影响右边。以下对保留后的非零多项式再次使用这个次数等式。
