# 正整数标号的树给出更强的界

## G720a　一个初等引理

考虑正整数标号 $p_j$ 的有限有根树，给根指定一个虚拟父结点，标号 $P>0$。每点带整数 $c_j\ge2$，满足
$$
         c_j p_j=p_{\rm parent}+\sum_{\rm children}p_i .
$$
对子树 $\mathcal A$，令 $a$ 为其根，记
$$
  d(\mathcal A)=\gcd(p_{\rm parent(a)},p_a),\qquad
  T(\mathcal A)=\sum_{j\in\mathcal A}(1-\#\operatorname{child}(j))p_j .
$$
则
$$
 \begin{aligned}
 T(\mathcal A)&\le d(\mathcal A),\qquad
              T(\mathcal A)\equiv d(\mathcal A)\pmod2,\\
 1\in\{p_j:j\in\mathcal A\}
        &\quad\Longrightarrow\quad
                 T(\mathcal A)\le2-d(\mathcal A).             \tag{720}
 \end{aligned}
$$

一条链上相邻标号的最大公因数向下不变，等于叶标号，标号严格递减。最后一个断言从叶向上用 $c_j\ge2$ 归纳。因此链的 $T=d$，含一则 $d=1$。任一子树若根前的标号为 $M$，链时有 $T\le M/2$。非链时 $T\le0$，因为在首次分叉、分叉点标号为 $A$ 时，$k\ge2$ 棵子树各贡献至多 $A/2$，本点贡献 $-(k-1)A$。这也是仅用整数证明第一式的方法。

## G720b　沿一条含一的支归纳

从子树根到首次分叉点，$T$ 及 $d$ 都不变。设该点标号为 $A$，各子树的根标号为 $B_i$，$d_i=\gcd(A,B_i)$。有
$$
                  d=\gcd(A,\sum_i B_i).
$$
当 $A$ 奇，所有 $d_i$ 及 $d$ 为奇数。当 $A$ 偶，$d_i\equiv B_i\bmod2$，$d\equiv\sum_i B_i\bmod2$。结合 $T=\sum_i T_i-(k-1)A$ 归纳得同余式。

若 $d=1$，末个不等式已得。否则 $d\mid A$ 且首次分叉前各标号均为 $d$ 的倍数，故可选一棵含一的子树，记作第一棵。用归纳假设 $T_1\le2-d_1$。

- 若 $k\ge3$，则 $T\le2-d_1-(k-1)A/2<2-d$。
- 若 $k=2$ 且 $A\ge2d$，则 $T\le2-d_1-A/2<2-d$。
- 只剩 $k=2,\ A=d$。此时 $A\mid B_1+B_2$，所以 $d_1=d_2$。由 $T_2\le d_2$ 得 $T\le2-d$。

这证明 (720)。在 $d>1$ 且末式取等时，首次分叉必须为最后一行，第二棵必为链，第一棵也必须在末式取等。若两棵均含一，可任选一棵作第一棵，故两棵都是末点标号为一的链。
