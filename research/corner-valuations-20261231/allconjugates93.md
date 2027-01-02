# 共轭差的总损失恰是余长修正

## G6067a　用递降的稳定子读出

继续 G6066，置 $a_0=a$，在每一步取首个存在且不被 $a_{i-1}$ 整除的负次下标 $m_i$，再取 $a_i=\gcd(a_{i-1},m_i)$。停止于 $a_h=1$。定义
$$
       R_\Gamma=\sum_{i=1}^h (a_{i-1}-a_i)m_i .
$$
当 $a=1$ 时取空和。每个非恒等旋转恰在首次没有固定负次项时计一次。由 [G5482](../extra-meridians-20261231/selflevels85.md) 的有符号差次公式，
$$
                  2\delta_\Gamma-1=k_j a^2-R_\Gamma .
$$
这里 $\delta_\Gamma$ 是全部有限点的正规化余长。用 $\Omega$ 而非 $V$ 比较，使每个下标直接成为整数。

## G6067b　仅一次下降时

若 $a>1$ 且 $\gcd(a,m_1)=1$，令 $S_j$ 为 G6066b 的前缀半群。则
$$
  S_\Gamma=a S_j+\mathbb N_0(a k_j-m_1),\qquad
  2\delta_\Gamma=1+k_j a^2-(a-1)m_1 .
$$
半群等式用 [G1346](../heights-20261222/basis41.md) 的有界幂基和末生成元实为一个目标多项式的次数。特别 $(a k_j-m_1)\in S_j$。第一负项就是 $z^{-1}$ 时，G6067a 恢复 [G6046](../critical-products-20261231/allfirstnegative92.md) 的余长等号。
