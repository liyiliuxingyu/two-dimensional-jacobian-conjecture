# 将两项损失一起估计

## G5010a　固定三元集

[G4944](../shift-relations-20261230/central79.md) 的分部积分和 [G4945](../shift-relations-20261230/momentfour79.md) 的配对估计只使用非负性及总和界。这里仍有，记 $s_Q=\sum_{i\in Q}a_i$，
$$
 \begin{gathered}
       0\le H_Q\le\tfrac72 s_Q\sum_{i\in Q}a_i m_{Q\setminus\{i\}},\\
  m_{\{i,j\}}=\frac{a_i a_j}{1-a_i-a_j},\qquad
       0<m_T\le8\prod_{i\in T} a_i\quad (|T|=3).
 \end{gathered}
$$
固定三元集 $T$，其权为 $t$，余集 $D$ 权为 $b\le1/2-t$。G5009 第一式中收集 $m_T$ 后的乘数可用下式控制，
$$
     \sum_{i\in D}\tfrac72(t+a_i)a_i+
         4\sum_{\{i,j\}\subset D}\frac{a_i a_j}{1-a_i-a_j}.
$$

## G5010b　用割线代替两个对角值

对 $0\le s\le1/2$ 有 $1/(1-s)\le1+2s$。因此上式的配对部分至多为
$$
 2\sum_{i\ne j}a_i a_j(1+2a_i+2a_j)
             =2\sum_i a_i(b-a_i)(1+4a_i).
$$
求和均在 $D$ 内。等号由交换有序对的两个标号得出。这里不再出现 $1/(1-2a_i)$，所以一个标号的权即使大于 $1/4$ 也可使用。关键是保留 $b-a_i$ 中的减项。
