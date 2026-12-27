# 两个首式对必定不同

## G1846a　若常数层相同

假定 $P_+=P_-=P$。由 (1844a) 取常数层相减得 $pP'\Delta Q=qP(\Delta Q)'$。若差非零，应有次数 $kp$，但 $Q_\pm$ 同为首一，所以 $Q_+=Q_-=Q$。反之亦然。

现在取 $D_h,T_h$ 中首次不全为零的层 $h$，必有 $0<h\le h_*<iL<SL$。如 [G1800](../critical-axis-20261223/distinct46.md)，置
$$
       \phi=\frac{pL QD_h-qL P T_h}{K},\qquad
                z=\frac{P'T_h-Q'D_h}{K}.
$$
由 $pL P'Q-qL P Q'=K$ 得
$D_h=P'\phi+qL Pz,\ T_h=Q'\phi+pL Qz$。两端 (1844a) 同层相减，有
$$
 pL D_h'Q+(pL-h)P'T_h-(qL-h)D_hQ'-qL P T_h'=0 .
$$
代入可得 $\phi'+(SL-h)z=0$。因此 $\phi\ne0$。

## G1846b　共振次数中必须除以分子尺度

由 (1845a)、(1843a) 及 $h<iL$，有
$$
              \deg\phi\le kS-b<k(S-h/L).
$$
而在
$$
               D_h=P'\phi-\frac{qL}{SL-h}P\phi'
$$
中，首项消去要求 $\deg\phi=k(S-h/L)$。因此次数恰为 $kq-1+\deg\phi\ge kq-1$，违反 (1845a)，因为 $b>ki\ge k$。这证明
$$
             \boxed{\qquad P_+\ne P_-,\qquad Q_+\ne Q_-.\qquad} \tag{1846}
$$
证明既允许 $\ell>1$，也不要求 $L=1$。
