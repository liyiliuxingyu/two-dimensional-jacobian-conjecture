# 纵向二次式顶端的两层

## G1585a　假设只涉及行列式的前三项

设
$$
 \begin{aligned}
     P&=T^3D(w)+T^2D_1(w)+T D_2(w)+D_3(w),\\
     Q&=T^2H(w)+T F(w)+E(w),\\
     [P,Q]_{T,w}&=\lambda(T^4+j_1T^3+j_2T^2)+O_T(1),
 \end{aligned}                                                \tag{1585}
$$
其中最后一行的 $O_T(1)$ 在本节表示次数至多一，$\lambda,j_1,j_2$ 为常数，$\lambda\ne0$。各系数为多项式，$D,H$ 首一且次数九、六，另假设
$$
            \deg F=5,\qquad E-F^2/(4H)=O(1)\quad(w\to\infty).
                                                               \tag{1585a}
$$
将证明矛盾。特别 $\deg E\le4$。最高次给 $3D H'-2D'H=\lambda$，可用 G1584b 平移 $w$ 而不改变这些假设。

## G1585b　两层的变形方程

与 G1545a 同样，对已匹配到相对第 $r-1$ 层的比较对，考察第 $r$ 层系数之差 $V,U$，$r=1,2$。恒可写成
$$
        V=3D u+D'v,\qquad U=2H u+H'v,\qquad
                              (5-r)u+v'=j                    \tag{1585b}
$$
其中 $j$ 是该层行列式之差除以 $\lambda$ 后的系数。矩阵行列式为 $\lambda$，故 $u,v$ 为多项式。最后一式由 $T\mapsto T+T^{1-r}u,\ w\mapsto w+T^{-r}v$ 作用于 $\lambda T^4$ 的相对变化得到。对第一层用比较对 $T^3D,T^2H$，$j=j_1$ 为常数。

当 $j$ 为常数且 $\deg U\le6$ 时，若 $\deg v=b\ge2$，则 $6-2b/(5-r)=0$。两层的例外分别是十二和九。第一层可用 $P\mapsto P+\theta Q$ 消去十二次项，因为 $v=(3DU-2HV)/\lambda$ 的改变量为 $-2\theta H^2/\lambda$。故 $v=mw+n,\ u$ 为常数。由于 $\deg F=5$，
$$
                 2u+6m=0,\qquad [w^5]F=6n\ne0 .             \tag{1585c}
$$
这里用到 $H$ 的五次项已消去。
