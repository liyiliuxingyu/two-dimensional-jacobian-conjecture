# 两图模型中的归一化及首个正层

## G2369a　对所有层同时换单位

以下在 G317 交换目标使 $a=mi,\ b=mj-1,\ p=ar+i,\ q=br+j$。取 $z=\mu L/w^r$，并将 $X,Y$ 各除以其 $L=0$ 处的最高 $w$ 系数。选择 $\mu$ 使两个首式 $A,B$ 的常数项均为一且 $[z^a]A=1$。以 $\widetilde X,\widetilde Y$ 记换单位后的两个目标，写
$$
    \widetilde X=w^p\sum_{t\ge0} w^{-t} A_t(z),\qquad
    \widetilde Y=w^q\sum_{t\ge0} w^{-t} B_t(z),
                       \qquad A_0=A,\ B_0=B .
$$
$t$ 临时用作权降的整数。正层次数至多 $a-1,b-1$，因为两目标的最高 $L$ 项各只有一个。归一化的雅可比方程为
$$
 \begin{aligned}
   &\sum_{u,v\ge0}w^{-u-v}
       ((q-v)A_u'B_v-(p-u)A_u B_v')\\
   &\hspace{5mm}=\Lambda
       \left(z^N+\sum_{j=1}^N f_j w^{-rj-1}z^{N-j}\right)^n ,
                    \qquad f_j=\mu^j[T^j]\Phi ,
 \end{aligned}
$$
其中 $\Lambda= qA'B/z^{K-1}-pAB'/z^{K-1}\in K_0^*$。此式由 $L=z w^r/\mu$ 代入直接得出。

## G2369b　仿射分量上的额外信息

若有 $w=ct$ 的普通分量，这里 $t$ 在该仿射式内指原像参数，则由 G2367 有
$$
                 z=x+O(1/w),\qquad A(x)=c^{-p},\ B(x)=c^{-q}.
$$
并且由 G2328，$z$ 只有从常数项到 $w^{-r-1}$ 的项。若最后一项非零，其系数恰为 $-f_1$。
