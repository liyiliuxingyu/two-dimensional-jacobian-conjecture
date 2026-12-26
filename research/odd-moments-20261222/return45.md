# 局部形状怎样回到原投影

## G1708a　两个原函数同时展开

设 $e\ge6$ 为偶数，置
$$
       j=e/2-1,\qquad l=\min\{d>2:d\mid e\}.
$$
故 $3\le l\le e/2$。取 G1707 的点，若 $\lambda=1,2$，则 $e/\lambda-1\ge j$，且 $j\ge2$。由目标逆变换，在同一 $w$ 下有
$$
 \begin{aligned}
   P(x)&=P(\alpha)+H(w^m)+O(w^{mj+1}),\\
   Q(x)&=Q(\alpha)+G(w^m)+O(w^{mj+1}),
 \end{aligned}                                                  \tag{1708}
$$
这里 $w=w(0,x)$，$H,G$ 是无常数项的形式级数。即使 $A$ 是原两个函数的非线性组合，代回时含一个误差的项仍有至少 $mj+1$ 阶。

令 $R_0=Q,\ R_i=R_{i-1}'/P'$。若 $a_\alpha=g_\alpha$，则 $H'(0)\ne0$。从 $Q$ 减去
$$
                    Q(\alpha)+G(H^{-1}(P-P(\alpha)))
$$
余下阶至少 $mj+1$。对 $P$ 求导一次至多降 $m$ 阶，所减级数对 $P$ 求任意次导仍正则。因此 $R_j$ 在此无极点。

## G1708b　另一侧重数较小时

若 $a_\alpha>g_\alpha$，由 (1708) 知 $a_\alpha+1\ge2m$。特别
$$
             a_\alpha+1\le2(a_\alpha-g_\alpha).
$$
这一部分控制换回原投影时可能产生的极点。不能把某个变换后的 $A$ 直接用来计算原投影的全局次数 $N$。当 $\lambda\ge l$ 时，虽未取得 (1708) 的高阶余项，(1707) 已给
$$
                     \mu_\alpha\ge(l-1)a_\alpha .
$$
