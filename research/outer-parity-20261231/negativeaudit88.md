# 复核多项式部分的负幂

## G5649a　按首根归一

取 $h=t/2=4gv,\ d=ga$，故 $s=h+d$。令 $Q=J(w)=(F/F_t)^{1/t}\sim w$，有唯一的形式反函数。[G5608](../split-centers-20261231/testpoly87.md) 的 $P_k(w)$ 由 $Q^k$ 在 $w$ 上取多项式部分而得。写回 $Q$ 后，
$$
              P_k(w)=Q^k+\sum_{r\ge1} b_{kr} Q^{-r}.
$$
负部系数全是常数。对首根 $\zeta^i W(p)$，仍令 $Z=T_0^{E/4} W(p)^v$，$H_i=\zeta^i Z^{1/v}$。外侧代入有 $Q_i=H_i(1+O(H_i^{-d}))$，由 [G5132](../outer-cycles-20261230/independentp81.md)、[G5142](../outer-cycles-20261230/secondweight81.md)。这里 $p$ 独立，$H_i$ 吸收了首根随参数的全部变化。

## G5649b　负次有常数项却无同次变化

$Q_i^{-r}=H_i^{-r}+O(H_i^{-r-d})$，而 $-r-d<k-d$。故在 $H_i^{k-d}$ 的系数中，若 $k<d$，负部可能贡献 $b_{k,d-k}$，但它对 $p$ 求导为零。直接变化只来自 $Q_i^k$。这正是 [G5643](../split-centers-20261231/firstchange87.md) 在 $o-u<0$ 时的含义。

这个结论只保证首个可能的变化。若比较比 $k-d$ 更低的负次，不能继续丢掉全部负部变化。后面改用比 $d$ 深的降次时，只在正指数上逐项识别系数。
