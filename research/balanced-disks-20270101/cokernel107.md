# 不取等时能少多少个系数

## G7191a　定义四个非负整数

记 $\beta_k,\beta_k^-$ 为 $\mathcal W_k,\mathcal W_k^-$ 的原盘局部条件余核维数，按 [G7039](../paired-branches-20270101/globalconditions105.md) 定义。原格相对新格的长度增加恰为 $C(k)$，故
$$
 \begin{aligned}
  \dim\mathcal W_k&=1+k(1-\delta)+C(k)+\beta_k,\\
  \dim\mathcal W_k^-&=k(1-\delta)+C(k)+\beta_k^- .
 \end{aligned}
$$
另记 $\tau_k,\tau_k^-$ 分别为 $\Phi_k,\Phi_k^-$ 在 $J_k$ 中的余维。G7190 与 G7175 给
$$
         \boxed{\quad \beta_k+\tau_k=\epsilon_k,\qquad
                  \beta_k^-+\tau_k^-=\epsilon_k^- .\quad}
$$

## G7191b　余额由有界代数决定

令 $\mu=1$ 当 $\mathcal U$ 有非常数，$\mu=0$ 当只有常数。由 G7185，
$$
            \epsilon_k=k(\delta-1+\mu),\qquad
            \epsilon_k^-=\epsilon_k+1-\mu .
$$
所有整数层都可使用这个分解。特别当 $\delta=0$ 时 $\mu=1$，两张映射均满。此时用第一层真低次映射就能一次消去任意给定的 G7190 系数，无需预先采用 [G7149](../graded-sections-20270101/straightlift106.md) 的逐权递降。

当 $\mu=0$ 时 $\delta\ge1$，若恰 $\delta=1$，则 $\Phi_k$ 必满，但 $\Phi_k^-$ 仍可能缺一维。不能把加宽空间的独立性直接转给固定纵首系数的空间。
