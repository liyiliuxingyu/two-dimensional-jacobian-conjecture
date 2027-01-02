# 对早出现的中心允许分开选取

## G5729a　一个中心内的循环

以 [G5067](../ramification-traces-20261230/earlygaps80.md) 的 $\ell_\omega$ 表示整数高度首差。若 $5\nmid\ell_\omega$，局部五条支在一个循环内，所选完整分量的并只可能全取或全舍。全取时用 [G5560](../separated-heights-20261231/filledclusters86.md) 的预备多项式取迹，置
$$
       \eta=(U^\circ-\Psi(T))/T^\rho=O(b^{-20z-5}) .
$$
将 $\eta$ 换成零对 $P_k(w)$ 的迹至多造成 $4k-20z-5$ 次的变化，剩下是次数至多 $k$ 的整数 Laurent 级数。

## G5729b　当一个循环拆成五个

若 $\ell_\omega=5D$，[G5067](../ramification-traces-20261230/earlygaps80.md) 给 $1\le D\le z$。把 $X$ 写为 $T^{z-D}Z$ 后，$Z$ 是 $T^{-1},T^{5D}\eta$ 的幂级数，来自五个非零单根的分别提升。$w/T$ 通过 $T^{-D}Z$ 依赖此变量。故每一条所取支在替换扰动后，$P_k(w)$ 的误差次数至多
$$
     4(k-D)-20(z-D)-5
                  =4(k-z)-16(z-D)-5 < 4k-B .
$$
置零后的每一条都是 $T$ 的整数 Laurent 级数，不必将五根先求和。这恢复 [G5570](../split-centers-20261231/firstnoise87.md) 的关键一步。最后对任意次数至多 $k$ 的整数级数，用 $T/T_0=1+O(b^{-B})$ 作替换，误差至多 $4k-B$，而 $T_0$ 只含 $w_0$ 的整数幂。
