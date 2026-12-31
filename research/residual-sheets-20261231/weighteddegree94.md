# 所有前缀盘合成一条严格式

## G6194a　统一的平方上界

定义
$$
                   Q=\sum_{i=1}^j
                          \frac{\alpha_i-\alpha'_{i+1}}{b_i a_i} .
$$
将 G6193 每一条链的长度、重数平方及片数代入 G6192，得
$$
   -\sum_{u\in\mathcal J}\frac{m_u t_u^2}{L_u}
                  =D^2/L<\frac{d^2}{k}\left(\frac{pq}{M}-Q\right).
$$
初始丛面的平方为 $Lpq d^2$，原层次数为 $kM$。左边仍用 G6179 的精确等式，右边为严格上界。

## G6194b　用每个组的次数作权

令
$$
        H=\sum_{u\in\mathcal J}L_u m_u,\qquad
                 \bar u=\frac1k\sum_{u\in\mathcal J} c_u\,m_u/b .
$$
由 G6190，$\bar u\ge1$，$H=k b^2 a\bar u$。取 $t_u=L_u$，上式的左边为 $-H$，$d=H$，从而
$$
                \boxed{\quad Q<\frac{pq}M+\frac1{b^2 a\bar u} .\quad}
$$
同一层用任意正权都不能进一步减小末项。由 Cauchy 不等式，
$$
        d^2\le\left(\sum_u m_u t_u^2/L_u\right)H .
$$
在最后层仍为原层最后一层的情形，G6191 给 $\bar u=B/b$ 以及 $b^2 a\bar u=(A-B)B/k$。其余情形只知 $\bar u$ 是若干同余正整数的加权平均。
