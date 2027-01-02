# 每个选中组都给出同一整数的正代表

## G6175a　同时比较两个整轮换

记唯一盘外轨道的参数为 $r,m,h$。由 G6172，$J_*$ 在 $s$ 张活动片上为整轮换，$\omega=J_*^m$。令 $\sigma_j$ 为选中组的标号到 $\mathcal A$ 的映射。有
$$
   \sigma_j J_j=J_*\sigma_j,\qquad
                \sigma_j J_j^{m_j}=\omega\sigma_j .
$$
第一式表明等变满射的纤维数相同，并给出 $s\mid L_j$。两式合用得
$$
       m_j\equiv m\pmod s,\qquad
       L_j=c_j s,\qquad m_j=m+u_j s,\qquad
             c_j\ge1,\quad u_j\ge0,\quad \sum_j c_j=k .
$$
所有数都是整数。$u_j$ 非负依赖 $0<m<s$ 和 [G468](../widths-20261220/slice25.md) 的 $m_j>0$。这组式子并未断言上层盘边是整轮换，盘边的轮换数可为 $\gcd(m_j,L_j)$。

## G6175b　需要和交数比较的量

置
$$
                   H=\sum_{j\in\mathcal J}L_j m_j .
$$
由上式，
$$
                  H=k m s+s^2\sum_j c_j u_j\ge k m s .
$$
若 $k=1$，只可能有一个选中组且 $L_j=s$。一般 $k$ 时不将 $m_j$ 直接相加作下层的某个极阶。要和 $H$ 比较的是上层按 $L_j$ 作为权的除子平方。以下先独立计算每组的交数，保留 [G470](../widths-20261220/together25.md) 的普通标记。
