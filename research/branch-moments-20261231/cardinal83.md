# 由有界支数确定同尺度支数

## G5294a　同一条迹的两种来源

有界支上 $K_0(w)$ 保持有界，$J(w)X$ 仍有 G5291a 的有界支误差和 G5292 的展开。因此 $\mathcal Z$ 的总迹中 $T^s$ 的系数是
$$
                  \nu\left(b_0+R_0
                 \sum_{\alpha\in I} J(\alpha) A(\alpha)/h(\alpha)\right).
$$
由 G5289，它必须为零。若 $I$ 空，则 $b_0=0$，该分量没有任何支，矛盾。所以按 G5292 必有 $I$ 全取。

## G5294b　插值的最高项

由 $R'=-w/(2A^{5/2})$，有
$$
      R-R_0\sim\frac{w^{-\mu}}{2\mu\Delta^5},\qquad
                [w^j] E_0=\frac{R_0\Delta}{\mu}.
$$
后一式由 $E_0=A^3(R^2-R_0^2)/w^2$ 得出。将 $f=J/w$ 代入 G5292 的插值式，得到
$$
      R_0\sum_{\alpha\in I} J(\alpha) A(\alpha)/h(\alpha)
            =-\frac{R_0\Delta}{[w^j]E_0}=-\mu .
$$
因此 $b_0=\mu$。这一步必须使用严格正次的 $J$，否则 $J/w$ 可能不是多项式。
