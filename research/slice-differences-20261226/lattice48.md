# 删支理想是选支迹对偶的倍数

## G1963a　只在可分部分取迹

沿用 G1961，以下的迹一律是 $\operatorname{Tr}_{L/K}$。若 $U$ 是 $L$ 中的满秩 $A$ 格，记
$$
 U^\vee=\{a\in L:\operatorname{Tr}(aU)\subset A\}.
$$
迹配对在 $L$ 中非退化。这可在分裂域看成各坐标对应相乘再相加。于是 $U^\vee$ 是 $\operatorname{Hom}_A(U,A)$ 在 $L$ 内的具体实现。设 $J$ 也表示在 $L$ 中的像，则有
$$
                       \boxed{I'=J R^\vee\subset R.}             \tag{1963}
$$

**证明。** 在 $\operatorname{Hom}_A(B,A)$ 中被 $I$ 消去的子模正是从 $R$ 拉回的对偶。G1962 把它同构到 $\operatorname{Ann}_B I=I'$。将 $\Delta$ 的两份都投影到 $L$，在分裂域标出各个点。两点不同时，至少一个坐标不同，故对应的 $\Delta$ 为零。这里坐标生成一般代数，因为模 $t$ 的环由坐标单项式张成，提升一组基即可。两点相同时，差商的行列式为该点的 $J$。因此对应 $a\in R^\vee$ 的泛函在此同构下投影为 $Ja$。而 $I'$ 在 $R$ 中的投影单射，得证。

## G1963b　格长

取 $\widetilde R=\prod_i\mathbb C[[s_i]]$ 为 $R$ 的正规化，$t=s_i^{k_i}$。这里各因子是完备离散赋值环，剩余域为复数，吸收单位的 $k_i$ 次根即可这样取参数。记
$$
               \delta=\ell_A(\widetilde R/R).
$$
对两个满秩格 $U\subset V$，有 $(U^\vee)^\vee=U$ 和 $\ell_A(U^\vee/V^\vee)=\ell_A(V/U)$。取 $V$ 的基使 $U$ 对角化，再取相应的迹对偶基即得。由幂基的迹得
$$
 \widetilde R^\vee=\prod_i s_i^{1-k_i}\mathbb C[[s_i]],\qquad
 R\subset\widetilde R\subset\widetilde R^\vee\subset R^\vee .
$$
具体地，$s_i^d$ 在此域因子的迹是当 $k_i\mid d$ 时的 $k_i t^{d/k_i}$，其余为零。分别乘 $1,\ldots,s_i^{k_i-1}$ 可检测每个负指数是否越界。
