# 两个终点的首式一定不同

## G1800a　任意一次首次差的线性化

设 (1799) 在两端的首式同为 $P,Q$，且剩余的首次不同在 $u^h$，$0<h<S$。在这一层令 $D=\Delta A_h,\ T=\Delta C_h$。将 (1799) 相减，低次交叉项抵消，得到
$$
     pD'Q+(p-h)P'T-(q-h)DQ'-qP T'=0.
$$
与 G1791a 一样，置 $\phi=(pQD-qPT)/K,\ z=(P'T-Q'D)/K$。逆矩阵给
$$
     D=P'\phi+qPz,\qquad T=Q'\phi+pQz .
$$
代入线性化式，得到 $\phi'+(S-h)z=0$。特别只要 $(D,T)\ne(0,0)$ 就有 $\phi\ne0$，且
$$
             D=P'\phi-\frac q{S-h}P\phi' .                   \tag{1800}
$$

## G1800b　次数既不能共振也不能普通下降

若 $P_+=P_-=P$，两条首式方程相减得到 $pP'\Delta Q=qP(\Delta Q)'$。非零的 $\Delta Q$ 应有次数 $kp$，与同为首一矛盾，故 $\Delta Q=0$。由 (1798a) 必有 $g>0$，并存在 G1800a 的首次差 $h\le g<\tau/2<S$。这时
$$
     \deg D\le kq-b,\quad \deg T\le kp-b,\qquad
     \deg\phi\le kS-b<k(S-h).
$$
末式因为 $b\ge Bd>kh$。所以 (1800) 的首项不会消失，$\deg D=kq-1+\deg\phi\ge kq-1$，矛盾。反过来若 $Q_+=Q_-$ 同样用首式方程得 $P_+=P_-$。因此
$$
                 P_+\ne P_-,\qquad Q_+\ne Q_- .              \tag{1800a}
$$
