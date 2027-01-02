# 长轨道点的其余坐标

## G7097a　一个简单根的第二行

将全部长轨道点编号为 $1,\ldots,D$，记点为 $p_j$。对每个 $i$ 固定 G7091 的元素 $Q_i$。在 $p_j$ 的一个代表根 $a$ 处，沿用 G7092 的 $\sigma$，写
$$
          U=\sigma^{-1}A_U(Y)+C_U(Y)+O(\sigma),
                              \qquad U\in W .
$$
其中 $A_U(Y)=Y^R T_U(Y^s)$，这对 $s=1$ 也成立。因 $A_P(a)=0$ 且 $A'_P(a)\ne0$，在 $P=\lambda$ 上
$$
         Y=a+\sigma\,\frac{\lambda-C_P(a)}{A'_P(a)}
                                          +O(\sigma^2).
$$
当 $i\ne j$，$A_{Q_i}(a)=0$，于是
$$
      a_{ij}(\lambda):=Q_i(p_j)= C_{Q_i}(a)+
                      \frac{A'_{Q_i}(a)}{A'_P(a)}
                                     (\lambda-C_P(a)).
$$

## G7097b　斜率何时为零

记 $\mathcal O_i$ 为点 $p_i$ 所在的正中心轨道。当 $\mathcal O_i\ne\mathcal O_j$，$Q_i$ 在后一轨道上的 $A_{Q_i}$ 恒为零，所以 $a_{ij}$ 是常数。若 $\mathcal O_i=\mathcal O_j$ 且 $i\ne j$，G7091 给 $A_{Q_i}$ 在 $a$ 恰有简单零，故 $a_{ij}$ 真一次。

固定 $i$，其余点在 $Q_i$ 坐标下的值两两不同，因为它给 $C$ 到射影直线的同构。这里说的是固定一般 $\lambda$ 的值，不排除两个不同的一次函数在特殊 $\lambda$ 处相等。
