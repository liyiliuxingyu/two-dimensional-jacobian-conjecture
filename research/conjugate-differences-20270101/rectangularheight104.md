# 矩形的两张极阶表

## G6950a　第一张表由伴随的极点确定

回到 [G6913](../simple-directions-20270101/genusnecessary103.md)，令 $k=\overline{\mathbb C(f)}$，$C=C_F$，$F=f$，另一目标记 $G$。矩形指数为 $u(A,B),v(A,B)$，$S=u+v$，$u,v$ 互素且大于一。下文固定
$$
          n=uB,\qquad K=S+1\ge6,\qquad
          Z=W_F=[F^{1/u}]_{\ge0,y}.
$$
这里的 $K$ 只表示整数。由 [G6911](../simple-directions-20270101/anyaux103.md)，$x,Z$ 生成 $k(C)$，无须限制 $B$。在高重根 $c$ 上依 [G6919](../simple-directions-20270101/verticalends103.md)，每个末组 $i$ 含 $u m_i$ 个根，将每个根 $\alpha$ 的 $E_\alpha$ 设为该组的 $E_i$。于是
$$
       E_\alpha=\max(0,\nu_c G_\alpha)/v,\qquad
                       \sum_{c,\alpha}E_\alpha=m/v .
$$
其余底值取 $E_\alpha=0$，$m$ 是目标映射的次数。

## G6950b　另一张表只取实际极阶

令 $p_\alpha=\max(0,\nu_c Z_\alpha)$。除高重根外全部为零，见 [G298](../square-20261219/rows19.md) 和 [G6898](../simple-directions-20270101/projectpart103.md)。在高重根处若没有 $p_\alpha>E_\alpha$，则由 G6949 已有
$$
                     D_c\le2(n-1)\sum_\alpha E_\alpha .
$$
要推广这条不等式，不能把 $p_\alpha$ 始终按 $E_\alpha$ 计。下面对实际超出的底值单独处理。即使局部有 $p_\alpha>E_\alpha$，也有可能由根差之间的相消使这条不等式仍然成立。
