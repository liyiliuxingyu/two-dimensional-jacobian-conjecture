# 两处反解的符号与精度

## G5650a　导数为何有减项

记 $\ell=ov$。沿 [G5642](../split-centers-20261231/invertgrid87.md)，第一条迹的首项为 $\sigma_o Z^o$。用 $\Delta A$ 表示 [G5643](../split-centers-20261231/firstchange87.md) 的参数函数减去零处的值。$u$ 为偶整数时，同一条迹在 $Z^{o-u}$ 的直接系数变化为
$$
                  \ell C\,\sigma_{o-u+4g}\Delta A .
$$
目标固定，故解出的 $Z$ 的相对变化在此处要除以 $o\sigma_o$，取负号，再乘 $Z^{-u}$。传到另一行的首项 $\sigma_{o+u} Z^{o+u}$ 后，乘数中有 $(o+u)\ell/o=\ell+d$。因此在相同次数处相减，得到 [G5644](../split-centers-20261231/determinant87.md) 的 $K$。这项由 G5649 的负部常数无法消去。

## G5650b　保留两个降次量

将 $Z$ 换为第一条迹的反解，所知相对误差次数为 $-B-oa$。作用于第二条迹时，最高次数为 $oE+uE$，故绝对误差至多 $oE+uE-B-oa$。若 $K\ne0$，第二条反解再除以次数 $oE$ 的项，精度只到 $uE-B-oa$。在最小正偶标号 $m$ 的行中，奇标号上界为 $mE-uE$，故这两次变换仍足以比较 $mE-B-2$，因 $oa>2$。

上述检查支持 [G5646](../split-centers-20261231/paramgrid87.md) 的误差记账。它未给 $K=0$ 时的有效导数。
