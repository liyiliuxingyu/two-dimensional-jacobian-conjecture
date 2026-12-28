# 多项式迹在指定范围内的下降

## G2219a　次数界与恒等式

记
$$
       B=\left\lfloor\frac{H_0-1}{N}\right\rfloor,\qquad
       S_j=\sum_{i\in F}c_i^j,\qquad B\ge r .
$$
对 $1\le j\le B$，存在唯一次数至多 $j$ 的多项式 $T_j$，使
$$
        \operatorname{Tr}_C(w^j)=T_j(w_*),\qquad
            [s^j]T_j(s)=a_0+S_j .                            \tag{2219}
$$
左边按 $t$ 取迹。有限处由曲面有限且 $w$ 正则，它是 $t$ 的多项式。无穷处按全部标号相加。式 (2218) 说明 $w_E^{-j}\operatorname{Tr}_C(w^j)$ 在 $H_0$ 阶之前只有整幂。因 $Nj<H_0$，全部非正幂为 $w_E$ 的次数至多 $j$ 的多项式。以 $w_*$ 代替 $w_E$ 的误差是 $O(u^{H_0-Nj})$，趋于零。剩余差是 $t$ 的多项式且趋于零，必恒为零。最高系数直接在 $u=0$ 读取，允许为零。唯一性由 $w_*$ 非常值得到。

## G2219b　取非整幂的投影

写 $T_j(s)=\sum_{k=0}^j A_{jk}s^k$，并取 $A_{00}=a_0+b_0$。对 $0\le j\le B$，
$$
 \sum_{\rho\in I}V_\rho^j
  -\sum_{k=0}^j A_{jk}(-x/\alpha)^{j-k}V_1^k
                  \ \in\ \mathbb C[[x]]+u^\beta\mathbb C[[u]] .    \tag{2219a}
$$
因为归一化后被移去的远支项仅有整幂至所用精度。右边所写的集合只作为 $\mathbb C[[x]]$ 模使用。不能随意把此式乘以 $V_1$ 或其他含非整幂的因子。

若 $C$ 只含远支，这一步还能将次数界改用 [G2185](../boundary-orders-20261226/tangent50.md) 的首次非整幂阶 $h$，参见 G2224。后续混合分量要保留左侧第一项。
