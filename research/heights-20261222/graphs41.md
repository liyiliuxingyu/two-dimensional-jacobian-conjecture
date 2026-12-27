# 把自对应的贡献逐个扣去

## G1341a　有理图的两个高度

由 [G345a](../contact-20261220/cyclic20.md)，若 $g>1$，对某个 $c\in\mathbb C$，每个非恒等元均有形式
$$
          R=c+(X-c)/\lambda,\qquad
                       S=\lambda Y+\eta_\lambda(X),\qquad
        \lambda\in\mu_g\setminus\{1\}.
$$
这可由 $X-c$ 的循环伸缩及保面积直接读出。比较纵向首项及次高项，置 $A_0(X)=[Y^b]P$，
$$
      m_0(X)=-[Y^{b-1}]P/(b A_0(X)),\qquad
                   \eta_\lambda(X)=m_0(R)-\lambda m_0(X).
$$
因 $[X^a]P=Y^b$，两项均在无穷为零。若 $\eta_\lambda=0$，图为保持 $F$ 的非恒等仿射变换，与 [G1225a](../critical-20261221/coincident39.md) 矛盾。记其有理函数次数 $j_\lambda>0$。

## G1341b　次数恒等式

将 $S-\lambda Y-\eta_\lambda(X)$ 以既约分母清分母。它的 $X$ 次数为 $j_\lambda$，首系数为非零常数乘 $S-\lambda Y$。故此图恰用去一条射线，不占用轴因子。由 G1335、G1340，得到
$$
 \begin{gathered}
      g\mid L,\quad E_Z=\mu_L\setminus\mu_g,\quad
            m_Z=b_0 r,\quad M_Z=b_0 r+L-g,\\
      n=hr-\sum_{\lambda\ne1}j_\lambda,\qquad
          3g\le d_Z\le M_Z,\quad m_Z<n .
 \end{gathered}                                                \tag{1341}
$$
最后一个严格不等式见 [G1249](../critical-20261221/transpose39.md)。空和时 $g=1$ 公式不变。
