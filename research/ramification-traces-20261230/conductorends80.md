# 用参数共轭重算偶次模型的导子

## G5074a　两类中心的共轭差

记第一、第二类中心集为 $\mathcal A,\mathcal B$，$B_0=|\mathcal B|$，并令
$$
       D_*=\sum_{\omega\in\mathcal A}\ell_\omega,\qquad
       B_3=|\{\omega\in\mathcal B:\omega^3=1,\ \omega\ne1\}| .
$$
每个 $\omega\in\mathcal A$ 的四个提升均给 $4(\rho-\ell_\omega)$ 的极阶。对 $\mathcal B$ 中的提升，除掉恒等，先按 [G4971](../shift-relations-20261230/stationary79.md) 的 $u^{n-3}$ 奇次项比较。若 $\zeta^3\ne1$，极阶为 $3-n$。

若 $\zeta^3=1,\ \zeta\ne1$，下一个 $u^{n-1}$ 项给 $1-n$。因 $\Psi$ 的差此时至少 $u^n$ 阶，不会相消。$\zeta\mapsto\zeta^{-4}$ 在三次单位根上为置换，后一类正好 $B_3$ 个提升。

## G5074b　合并总数

对临界像记有限正规化余长总和为 $\delta$，按 G5045 的导子式，减去第一坐标导数的次数 $n-1$。得到
$$
 \begin{aligned}
      2\delta={}&48s^2+16(s-B_0)\rho-16D_*\\
          &+(4B_0-1)(3-n)-2B_3-(n-1)\\
       ={}&16s(6s-5j+2)-2\\
          &-20(4z+1)B_0-16D_*-2B_3 .
 \end{aligned}
$$
所有项都是从临界参数一侧求得，未使用 G5071 中有界底点的数目。下一章从另一侧计算同一整数。
