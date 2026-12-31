# 从模条件到重数差

## G6234a　两边相隔至少一个完整步长

在 $\gamma>1/B$ 时，正段的 $m_t\gamma>1$，负组的 $m_t\gamma<1$。在 $\gamma=1/B$ 时前一严格式换为等号，后一式仍严格。故任何正段 $t$ 与任何负组 $r$ 有
$$
         m_t-m_r\ge b a,\qquad n u< e .
$$
不需要这两项来自同一个节点。用 G6233 的权 $c_t=d_t/(ba)$，定义 $\bar u_+$ 为正段上 $m_t/b$ 的加权平均，$\bar u_-$ 为负组上相应的平均，分母都是 $k$。于是
$$
     \bar u_+\ge\bar u_-+a,\qquad
       \bar u_-=\bar u\quad\text{按负组取权} .
$$
后一平均就是 [G6194](../residual-sheets-20261231/weighteddegree94.md) 的量。这里第一式也可将左边换成正段最小值，右边的平均换成负组最大值再加 $a$。

## G6234b　短边临界时更明确的范围

此时 $n=1,\ e=B/b$，故 $e\equiv u\bmod a$ 且 $e\ge u+a$。低重根每个 $c$ 有 $A_c=B-b a c_c$，$c_c\ge1$，$\sum c_c=k$。高重根同样写为 $A_c=B+b a c_c$，这些 $c_c$ 之和也是 $k$。低重根由 [G464](../widths-20261220/finite25.md) 另要求 $a c_c\nmid e$。

$\ell$ 个根各有一个正整数 $c_c$，故 $\ell\le 2k$。将全部 $c_c$ 相加得 $2k$ 只在已经证明 $t=\ell$ 的场合使用。
