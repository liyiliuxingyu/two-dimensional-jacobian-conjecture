# 固定三元集后的余项估计

## G4948a　四元集损失

固定 $T$，写 $t=s_T$，余集为 $D=I\setminus T$，权和 $b=s_D\le1/2-t$。由 G4945 对每个四元集的上界，按其中的三元集收集，
$$
 \begin{aligned}
    \sum_Q H_Q
     &\le\sum_T m_T\sum_{i\in D}\tfrac72(t+a_i)a_i,\\
    \sum_{i\in D}\tfrac72(t+a_i)a_i
     &\le \tfrac72(t+\tfrac14)(\tfrac12-t)\le \tfrac{63}{128} .
 \end{aligned}
$$
最后的抛物线在 $t=1/8$ 取最大值。这一步同时用到单个平移量至多一以及总平移量至多二。

## G4948b　二元集的和

对 $D$ 中两个不同标号，凸性或直接通分给
$$
           2 v(a_i+a_j)\le v(2a_i)+v(2a_j).
$$
按两侧对称求和，得
$$
 \begin{aligned}
         \sum_{J\subseteq D}m_J
           &\le \tfrac12\sum_{i\in D}a_i(b-a_i)v(2a_i)\\
           &\le b^2/2\le 1/8.
 \end{aligned}
$$
第二行因 $(b-a_i)/(1-2a_i)\le b$ 等价于 $a_i(1-2b)\ge0$。只用 $v\le2$ 会失去所需的常数。
