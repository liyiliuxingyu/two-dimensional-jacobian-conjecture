# 任意中间尺度的精确计数

## G6227a　源正段的和

仍取 $1/B<\theta<P$ 避开全部支撑项，$\alpha_i>\theta>\alpha_{i+1}$。半径 $|T|^\theta$ 与 G6208 的半径之间没有穿孔，因为 [G5478](../extra-meridians-20261231/cutoff85.md) 给出每一条真像的全部正幂。结合 G6223 至 G6226，得
$$
   \boxed{\qquad C(\theta):=\sum_{E\in\mathcal E(\theta)}J_E
                            = b_i a_i^+ .\qquad}
$$
在任一非平凡下层仍有真像保留前 $i$ 项时，还由 G6209 得 $C(\theta)=k b_i a_i$。左侧完全由原平面的高重根树计算。

## G6227b　两端的复核

$\theta$ 充分接近 $P$ 时，穿过的正段就是所有终式前的段，$b_1=1$。由 [G3004](../local-fibres-20261227/ending56.md)，这时
$$
                 s^+=\sum_t\ell_t .
$$
$\theta$ 从上方趋向 $1/B$ 时，穿过的只有每个高重根的初始段，故
$$
                 C(1/B+)=\sum_{A_c>B}(A_c-B).
$$
若 [G5477](../extra-meridians-20261231/withoutbase85.md) 的辅助多项式一次，则只有一个高重根，末层在 $1/B$ 以上结束。此时上式为 $A-B$，与 [G6191](../residual-sheets-20261231/lastgroups94.md) 的长边实际盘吻合。若辅助多项式非一次，$1/B$ 是支撑项，不能用上式代替 $C(1/B-)$。为记号统一，在 $0<\theta<1/B$ 定义 $C(\theta)=A-B=b_h a_h^+$。
