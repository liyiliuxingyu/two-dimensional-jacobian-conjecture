# 充分大的第三个素数

## G2008a　再降到一次截断

固定两个素数 $7\le p<q$。对一切充分大的素数 $P$，置 $D=pqP$，则对所有正整数 $m,l$ 及截断 $s$ 有
$$
 \begin{gathered}
    m+l=D,\qquad 1\le s<D,\\
    \boxed{\quad|\Theta(m,l,s)|<\infty
                 \quad\Longleftrightarrow\quad\gcd(m,D)\le s.\quad}
                                                               \tag{2008}
 \end{gathered}
$$
充分大的起点只允许依赖 $p,q$。下文给出证明及可直接核查的充分条件，不指定统一数值起点。这里不预设极限子集只在一个素数方向上交换整层。

必要性仍由 G1908b、G1909a。$s\ge q$ 已由 G2006 处理。以下设 $s<q,\ \gcd(m,D)\le s$，反设允许的参数无限。记 $h=pq$，取
$$
                   P>8h^2\Lambda(h-1),\qquad
      \Lambda(b)=\operatorname{lcm}(1,\ldots,b).              \tag{2008a}
$$
还须有 G2010 和 G2012 列出的辅助素数条件。G2013 解释它们在固定 $p,q$ 时为何最终成立。

## G2008b　一般的第一行

取 G1903、G1922 给出的两个不同子集，记
$$
 S_i^\pm=\sum_{\xi\in E_\pm}\xi^i,\qquad
 \Delta_i=S_i^+-S_i^-,\qquad
 W(j,k)=S_j^+S_k^+-S_j^-S_k^- .
$$
各频率下标均按 $D$ 周期延拓。$\Delta_i=0$ 若 $\gcd(i,D)\le s$，特别 $\Delta_1=0$。由 (1813) 得
$$
                 \sum_{j=1}^{D-1} W(j,1-j)/j=0.              \tag{2008b}
$$
其中 $j=1$ 项本身为零。由分圆自同构，单个和、差的零值只取决于 $\gcd(i,D)$。乘积中的两个下标不能随意独立改变。
