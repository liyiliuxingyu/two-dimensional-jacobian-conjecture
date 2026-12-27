# 任意公因数下的树不等式

## G729a　置换的长度

G720 的标号树可再加强。对子树 $\mathcal A$，设 $\delta$ 为其所有标号与根的父标号的最大公因数，$d,T$ 仍如 G720。则
$$
                     \boxed{\quad
           2\delta-d-T\in 2\delta\mathbb Z_{\ge0} .
                           \quad}                             \tag{729}
$$
特别不要求树上出现标号一。这里甚至可放开 $c_j\ge2$，只要求为整数，标号保持正数。

先记一个置换不等式。令 $A>0$，$A,B_1,\ldots,B_k$ 都是整数，$d_i=\gcd(A,B_i)$，$d=\gcd(A,\sum B_i)$，$g'=\gcd(A,B_1,\ldots,B_k)$。则
$$
           (k-1)A+2g'-\sum_i d_i-d\in 2g'\mathbb Z_{\ge0}.
                                                               \tag{729a}
$$
将各数同除 $g'$ 后可设 $g'=1$。在 $\mathbb Z/A$ 上依次作加 $B_i$、加 $-\sum B_i$ 的置换，乘积恒等，生成群传递。各循环拆成比其长度少一次的换位，总数为 $(k+1)A-\sum_i d_i-d$。它是偶数，且至少 $2(A-1)$。确实所有换位给出的图连通，从 $A$ 个孤点到连通图至少 $A-1$ 步合并连通分量。每逢这一步，当前两个元素必在累积置换的不同循环，合并循环一次。最终循环数仍为 $A$，必有同样多次分裂。得证。$k=0$ 直接成立。

## G729b　把子树的界接起来

设子树根标号为 $A$，其子结点标号为 $B_i$，由整数方程，根与父的最大公因数正是 (729a) 的 $d$。各子树有全局公因数 $\delta_i\mid d_i$。用 $T=(1-k)A+\sum T_i$，可精确分解
$$
 \begin{aligned}
  2\delta-d-T
  &=\sum_i(2\delta_i-d_i-T_i)\\
  &\quad+(k-1)A+2g'-\sum_i d_i-d\\
  &\quad+2\bigg(\sum_i(d_i-\delta_i)-(g'-\delta)\bigg).
 \end{aligned}                                                \tag{729b}
$$
末行非负。由 $g'$ 开始，逐个与 $\delta_i$ 取最大公因数，最后为 $\delta$，因为 $g'$ 整除全部 $d_i$，且父标号是 $A,B_i$ 的整数线性组合。每步当前值 $c$ 整除 $d_i$，故降低量 $c-\gcd(c,\delta_i)\le d_i-\delta_i$。若 $c=d_i$ 或 $\delta_i=d_i$ 显然，否则二者至多 $d_i/2$。由此及 (729a)，逐层归纳证明非负性。整除性也由 (729b) 归纳得到，每个 $g',\delta_i,d_i$ 都被 $\delta$ 整除。叶的两侧全为零。
