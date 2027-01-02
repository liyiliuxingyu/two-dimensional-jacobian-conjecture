# 第二张图的首系数与行列式

## G7456a　先以 q 为纵变量

沿 [G7455](lowchart110.md)，由 [G7450](xdegrees110.md) 知 $\deg_q F=3u$，且
$$
     [q^{3u}]F=z^{3ku}(1/z)^{u\mu}(1/z-c)^u=(1-cz)^u .
$$
同理 $\deg_q G=3v$，$[q^{3v}]G=(1-cz)^v$。因此 $z=0$ 的剩余次数正好是 $3u,3v$。这与单个外中心的质量三一致。另一个点 $z=1/c$ 的首系数却消失，两种边界需分开考察。

## G7456b　再按微分计算

由 $s=1/z$，$X_q=z^k$ 得
$$
          dX\wedge ds=z^{k-2}dz\wedge dq,\qquad
          F_zG_q-F_qG_z=-c_* z^{k-2}(z^k q+Z_*(z)).
$$
符号来自 $dq\wedge dz=-dz\wedge dq$。在 $z=0$ 的一般点行列式有恰 $k-2$ 阶零，在 $z^kq+Z_*(z)=0$ 的一般点有单零。两条曲线在这一仿射图中不相交，因为 $Z_*(0)=-1$。
