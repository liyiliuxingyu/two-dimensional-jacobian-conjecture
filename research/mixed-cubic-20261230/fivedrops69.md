# 第五次下降的两种来源

## G4160a　小参数

由 [G3904](../volume-form-20261230/numerator66.md)、[G3916](../volume-form-20261230/tos66.md)，$m=2a+1,\ k=m\ell-2>1$，$v=n/k$ 为正整数，$v\equiv a\bmod m$。写 $v=a+mD_*$，因 $0<a<m$，$D_*\ge0$。相乘并用 $n=mh+1$ 得
$$
                         h=a\ell-1+D_* k .
$$
若 $a=2,\ell=1$，则 $k=3$ 整除 $5h+1$，与 $h\equiv2\bmod3$ 冲突。其余 $a\ge2$ 时 $3a+1$ 和 $\ell(3a+1)-3$ 均至少七。若 $a=1$，必有 $\ell\ge2$，两数为四和 $4\ell-3$。

## G4160b　独立项只在小参数出现

置 $\zeta=\gamma/b$。用 G4135 到第五次下降，有
$$
 \begin{aligned}
   \widehat R_1&=0,\qquad \widehat R_3=r_3t^{n-2},\\
   \widehat R_4&=\Lambda\binom w2\zeta^2t^{n-2}+r_4t^{n-3},\\
   \widehat R_5&=(w-1)\zeta r_3 t^{n-3}+r_5 t^{n-4}.
 \end{aligned}
$$
第三层中用一次 $d_1 f^{a-1}$ 后，尚有 $w-1$ 个 $f$，取一次低项就给第五层的第一项。第四层的 $r_4$ 只能来自 $a=1$ 的 $(i,j)=(1,0)$。第五层 $r_5$ 只能来自 $(a,\ell)=(1,2)$ 的 $(0,1)$，此时由 $B_{01}\ne0$ 得 $r_5\ne0$。
