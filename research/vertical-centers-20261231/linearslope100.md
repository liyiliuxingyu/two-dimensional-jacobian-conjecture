# 底函数在另一层一般纤维上为一次

## G6669a　两个底直接生成上层

取 $K\subsetneq I\subsetneq J\subseteq L$，沿 G6665 的坐标。现在专门假设
$$
                   z=t_I,\quad T=t_J,\qquad
                     z=\lambda(T)w_J+\mu(T),\quad \lambda\ne0 .
$$
于是 $J=\mathbb C(T,z)$。斜率 $\lambda$ 本是有理函数，但它等于 $z$ 沿 $T$ 的 Hamilton 导数，在 $X_J$ 上正则。因 $T$ 满射，故 $\lambda\in\mathbb C[T]$。常数项 $\mu$ 尚可有极点。

由共同的面积，
$$
                dw_I\wedge dz=dw_J\wedge dT
                                =\frac{dz\wedge dT}{\lambda(T)} .
$$
在 $\mathbb C(T,z)$ 中固定 $z$ 求导，得 $(w_I)_T=-1/\lambda(T)$。

## G6669b　分离两个一元有理函数

取一般 $z=z_*$，使 $H(T)=w_I(T,z_*)$ 有定义。它的导数仍为 $-1/\lambda$。于是
$$
                 w_I=H(T)+G(z),\qquad
                       H\in\mathbb C(T),\quad G\in\mathbb C(z).
$$
确实差的 $T$ 导数为零。令 $v=w_I-G(z)$，则 $I=\mathbb C(z,v)$，在 $J$ 中 $v=H(T)$，从而 $[J:I]=\deg H>1$。不能把 $H$ 选成多值原函数，这里它来自已在函数域中的 $w_I$。
