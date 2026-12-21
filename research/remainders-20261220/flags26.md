# 逐行估计可有多少独立层

## G500a　先证明所数的列确实独立

记 $\mathbf M_j=(M_{0,j},\ldots,M_{b-1,j})$。从 (495) 有
$$
   w_{j+1}
      =-\left[D\!\left(\frac{F_j}{U-s}\right)\right]_{\ge0,y}
      =-\left[D\left(\sum_{h=0}^{b-1}M_{h,j}y^{-h}\right)\right]_{\ge0,y}.
                                                               \tag{500}
$$
因为 $w_j/(U-s)$ 只有负幂，$D$ 又最多把 $y$ 次数提高 $b-1$。若 $\sum_{j=0}^k c_j\mathbf M_j=0$，则 $\sum_{j<k}c_jw_{j+1}=0$。由 G495 的独立性，只有 $c_k$ 可能非零。$F_k$ 的 $y$ 次数 $rB>0$，故 $\mathbf M_k$ 的第一个非零位置是 $h=b-rB$。于是 $c_k=0$。这里最后一列虽被 (500) 送到零，仍须计入维数。

## G500b　逐层扣掉高阶主部和无穷处的消失

对 $0\le J\le k$，定义
$$
 \begin{aligned}
       n_{h,J,\xi}&=\min(qA_\xi-1,\ d_{h,J,\xi}),\\
       N_{h,J}&=\sum_\xi n_{h,J,\xi},\\
       R_J&=\sum_{h=0}^{b-1}\max(0,N_{h,J}-h).
 \end{aligned}
$$
则必要条件为
$$
          \boxed{\qquad k-J+1\le R_J
                         \quad(0\le J\le k).\qquad}            \tag{500a}
$$

取 $\mathbf M_J,\ldots,\mathbf M_k$ 的张成空间，用前 $h$ 行为零作递降过滤。记其中一个向量为 $(G_l)_l$，相应的 $F_j$ 线性组合为 $F$。若 $G_0=\cdots=G_{h-1}=0$，则 $F$ 的 $y$ 次数至多 $b-h$，且
$$
          G_h=\frac{[y^{b-h}]F}{P},\qquad
        hP'G_h+bP G'_h\in\mathbb C[x].
$$
第二式就是 (500) 中的 $y^{b-1-h}$ 行。若 $G_h$ 在 $\xi$ 的极阶等于 $P$ 的重数 $m=qA_\xi$，则该行会有单极，首系数带非零因子 $m(h-b)$。故极阶至多 $m-1$。此处**只在前面各行都为零的子空间**施加这个限制。

又由 G499c，$d_{h,j,\xi}$ 随 $j$ 不增，所以极阶至多 $n_{h,J,\xi}$。乘上共同分母 $\prod_\xi(x-\xi)^{n_{h,J,\xi}}$，用 (498a)，得到次数至多 $N_{h,J}-h-1$ 的多项式。因此第 $h$ 个过滤商的维数至多 $\max(0,N_{h,J}-h)$。相加并用 G500a 即证。

## G500c　末层对每一个高重根的检查

$P=\gamma P_0^q$，其中 $P_0$ 首一。由 $V$ 的最高 $y$ 次系数及 G494c，
$$
       [y^{rB}]F_k=\gamma' P_0^r,\qquad
       M_{(q-r)B,k}=\frac{\gamma'}{\gamma}P_0^{r-q},
            \qquad \gamma'\ne0 .
$$
因此每个根都必须容纳极阶 $(q-r)A_\xi$。若 $B=1$，所有高重根在 $h=q-r,\ j=k$ 的严格界为
$$
       L<(q-r)A_\xi-\frac{q-r}{p+q}(A_\xi-1),
$$
与必有的极阶矛盾。此时低重根也不存在，故直接排除。这是对短边参数最小情形的另证。若 $B>1$，此比较本身留有余量，不能同样排除。
