# 不分裂时的三次与二次

## G1452a　开根图

在 (1451) 置 $v=w+\gamma t$，记 $s=t$，得到
$$
  X=s^{-2},\quad Y=\kappa_2s^4+\kappa_3s^6+s^7w+\gamma s^8,
       \quad V=w/s+\kappa_3/s^2+\kappa_2/s^4 .
$$
横极轴的正则性消去 $s$ 的全部负次项。(1450a) 给 $s$ 的次数上界三和二。因此可写
$$
   P=d_3s^3+d_2s^2+d_1s+d_0,\qquad Q=G s^2+F s+E ,             \tag{1452}
$$
各个系数为 $w$ 的多项式。$F$ 在此仅为一次系数。由 $dX\wedge dY=-2s^4\,ds\wedge dw$ 得
$$
            P_s Q_w-P_w Q_s=\lambda s^4,\qquad\lambda\ne0 .
$$

## G1452b　沿轴次数

一项 $Z^j V^i$ 贡献 $s^a w^b$ 时 $a+b\le2j$，等号要求只取 $V$ 的 $w/s$ 项。故由 (1450) 得
$$
      \deg d_3=21,\quad\deg G=14,\quad
           \deg F\le15,\quad\deg E\le16 .
$$
前两项取等来自 $j=4r,i=7r$ 的非零项，其他项不能抵消。保持原坐标的变换 $(s,w)\mapsto(-s,-w)$ 使 $G,E$ 偶而 $d_3,F$ 奇。因此写成
$$
       d_3=w d(w^2),\quad G=H(w^2),\qquad
                        \deg d=10,\quad\deg H=7 .              \tag{1452a}
$$
