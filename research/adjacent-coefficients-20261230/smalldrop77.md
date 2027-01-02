# 比次数小的间距

## G4833a　两个尺度

设有 G4808 的相邻三项解序列，$q\to\infty$。由 G4827，$D=o(q)$。记
$$
       m=Y/X^D,\quad H(x)=1-x-m x^D,\quad Z_*=H^2,\quad
               x=X/w,\qquad \theta=x\,d/dx .
$$
沿用 G4809 的 $N,L,h,b$ 和 G4810 的 $F$，但只求 $k<N$ 的系数。写 $\ell=1/L,\ \beta=b/L$。则
$$
      (1-\ell\theta)F^2=(1-2\beta)H^4+2\beta H^2 F .
$$
凡在 $2D<k<N$，G4804b 给出
$$
       [F]_k=-\frac{(-3c)^{N-k}a_{N-k}}{h z_0 X^k}
             =C_q\,\gamma_q^k\, w_k ,
$$
其中 $w_k=e_{N-k}/e_N$，$C_q,\gamma_q$ 均为非零复数，与 $k$ 无关。换用 $F(\alpha x)$ 则 $\gamma_q$ 乘以 $\alpha$。

## G4833b　先短后长

先在 $D\to\infty$ 下，利用 $2D<k<3D$ 的短段证明 $mD\to0$。该段只有三列。短段上的近似必须一致到 $q^{-3}$ 的量级，否则几何关系无法保留到极限。

再对 $mD\to0$ 用 $k$ 与 $q$ 成比例的长段，导出与 G4832 对数凸性的冲突。后一步也适用于固定 $D$。最后另查固定 $D$ 而 $mD$ 不趋于零时的可能极限。
