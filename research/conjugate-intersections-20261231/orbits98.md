# 每个非对角轨道的整数

## G6452a　有向轨道的两种次数

固定 $i=o$，对 $H$ 的一个轨道 $\mathcal O\subseteq\Omega$ 取 $j\in\mathcal O$。令 $L_j=K(x_j)$，$B=L L_j$。则
$$
  [B:L]=|\mathcal O|,\qquad
  |\mathcal O|\,d_{oj}=[B:\mathbb C(x,x_j)]
$$
第二式要求 $x,x_j$ 代数独立。第一式因为 $H$ 中固定 $B$ 的子群就是固定 $j$ 的子群。第二式对照 G6449 消去 $[\mathcal N:B]$。故每个不在依赖类内的轨道都给正整数贡献。

交换有向对时同一复合域对 $L_j$ 的次数也等于 $|\mathcal O|$。故对偶轨道的大小相等、整数贡献也相等。自对偶轨道只数一次。

## G6452b　同行的有限计数

用 $\mathcal B_x$ 记 [G6314](../conjugate-traces-20261231/depblock96.md) 的依赖类。每个 $B_F$ 都是 $H$ 轨道的并，故
$$
        r_F=\sum_{\mathcal O\subseteq B_F\setminus\mathcal B_x}
             [L L_j:\mathbb C(x,x_j)] .
$$
特别 $r_F$ 至少为所列轨道数。若 $F'\subset F$，两个集合的差给出 $r_{F'}-r_F$ 的逐项正整数解释，允许整段差恰落在依赖类中。这里的轨道是一般点的有向嵌入对，不能直接等同于 [G6347](../conjugate-traces-20261231/orienteddegree96.md) 在长边参数线上的轨道。
