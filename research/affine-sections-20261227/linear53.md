# 雅可比方程只增加一个待定量

## G2446a　线性算子

置 $\Delta=qA'B-pAB'=\Lambda z^{K-1}$，$\Lambda\ne0$。由 [G2369a](../far-orbits-20261227/units52.md) 可知，右端归一为
$$
            \Lambda\left(z^N+
                  \sum_{s=1}^N f_s w^{-rs-1} z^{N-s}\right)^n.
$$
若 $l=rs+1$ 且 $1\le s\le N$，称该层有新系数，记其差为 $f$。在其他层没有这个未知量。对第 $l$ 层记
$$
     u=p+q-l,\qquad V=qBC-pAD,\qquad W=A'D-B'C .
$$
则比较雅可比的方程为
$$
         V'+uW=
         \begin{cases}
            n\Lambda f z^{K-1-s},&\text{有新系数},\\
            0,&\text{其余}.
         \end{cases}                                         \tag{2446}
$$
并恒有 $\Delta C=A'V+pAW,\ \Delta D=B'V+qBW$。

## G2446b　消去位移

令 $S=D(0)A'B-C(0)B'A$。由 (2445a) 消去 $\xi$，
$$
                        W(x)=c^l S(x).                       \tag{2446a}
$$
若 $C=D=0$，则由 $\Delta(x)\ne0$ 得 $\xi=0$，(2446) 也迫使任何新系数差为零。以下可以只研究非零的 $(C,D)$。

在右端为零时，由 [G2370a](../far-orbits-20261227/initial52.md) 的最低次论证，$V(0)$ 唯一决定解，核至多一维。允许一个新系数时解空间至多二维。这里算维数尚未加入 (2445a) 及目标的归一化条件。
