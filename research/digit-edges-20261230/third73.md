# 任意坐标与一条一次投影曲线

## G4485a　三条支撑的目标

沿 [G4373](../coordinate-support-20261230/open72.md)、[G4288](../quartic-support-20261230/scope71.md) 的所有条件。特别有正规仿射曲面 $Z$、开平面 $\mathcal U$、全局对合 $\iota$ 及 $\omega=dV\wedge dU=-x^m\eta$。设恰有三条分母支撑。假设在某组平面坐标 $a,w$ 中，前两条的不可约方程可写为
$$
             a,\qquad f=a^r w+P(a),\qquad
        r\ge1,\quad \deg P<r,\quad P(0)\ne0 .
$$
$r$ 在本段专指此指数。若开始时 $\deg P\ge r$，可把整除 $a^r$ 的部分移入 $w$。第三个不可约因子记为 $g$。不用给 $a,f,g$ 的原纤维次数设上限。目标是排除这个配置。这里的 $a$ 必为坐标，但 $f$ 不要求是坐标。

## G4485b　原几何给出的两个等式

公共开集 $\mathcal T=\mathcal U\cap\iota\mathcal U$ 从平面删去上述三条曲线。记 $b'=b^\iota$，$\mathcal J=\iota^*\eta/\eta$。由 [G4010](../conjugate-axis-20261230/determinant67.md) 至 [G4012](../conjugate-axis-20261230/fixedfactor67.md)，
$$
       \mathcal J=C a^{e_a} f^{e_f}g^{e_g},\qquad
              e_j=m R_j+l_j\ge m R_j>0 .
$$
另按 [G3934](../volume-form-20261230/logform66.md) 取从商面拉回的 $\Omega$，设 $F=\Omega/\eta$。$F$ 是非常数、无重因子的平面多项式，其零曲线恰为平面上逐点固定的曲线，且
$$
                         F'\mathcal J=F .
$$
后一等式来自 $\iota^*\Omega=\Omega$。平面上的固定点全在 $\mathcal T$。
