# 单个权的正规化余长

## G5312a　比较两次乘法的余核

乘 $z$ 把权 $a-1$ 送到权 $a$。按 G5311，正规化上该映射余核的长度为
$$
    Z_a=\sum_i\left(\frac{q_i}{J_i}
       +\left\{\frac{(a-1)q_i}{J_i}\right\}
       -\left\{\frac{a q_i}{J_i}\right\}\right).
$$
在每个代表盘上，这是幂次之差除以 $J_i$，高次单位不改长度。而旧曲线上余核的长度是 $k(2\delta-1)+\epsilon_a$。由 $zC_{a-1}\subset zN_{a-1}\subset N_a$ 与经过 $C_a$ 的链，得
$$
         \nu_a-\nu_{a-1}= Z_a-k(2\delta-1)-\epsilon_a .
$$

## G5312b　余长的有向公式

取 $0\le a<j$，从 $1$ 到 $a$ 累加，恰好避开权零。用 G5306 得
$$
       \nu_a-\nu_0=\frac aj-\sum_i\left\{\frac{a q_i}{J_i}\right\},
$$
$$
 \boxed{\Delta_a-\delta_R
       =\lambda_c-\lambda_{c-a}
                +\frac aj-\sum_i\left\{\frac{a q_i}{J_i}\right\}.}
$$
右边两种分数之差是整数，由 G5311b 也可直接确认。第二式中 $\lambda_{c-a}$ 的方向有意义，互换 $a$ 与 $-a$ 通常会改变答案。这一推导没有从两个长度之和倒推各自的值。
