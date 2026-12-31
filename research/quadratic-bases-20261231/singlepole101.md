# 唯一底值处只许一个负幂

## G6702a　排除主部中的次高项

令 $m=m_b$，$W=W_b$，$D=A-b=W^2$，并置
$$
        M(X)=\sum_{j=2}^{m} k_j h_{bj} X^{m-j}.
$$
其常数项非零。由 G6700，
$$
             \Phi=W^{-2m-1}M(D),\qquad
        C=-\frac{D^{2m+1}}{(D')^2M(D)^2}.
$$
若 $M$ 有根，必为非零复数。非常数多项式 $D$ 在有限点取此值，$C$ 出现极点。故 $M$ 为常数，$H_b=h(z-b)^{-m}$，$h=h_{bm}\ne0$。

## G6702b　顶点的底次数

同一分式表明 $D'$ 的每个根都是 $D$ 的根。若 $D$ 有 $s$ 个不同根，重根总共吸收 $\deg D-s$ 个导数零点，故 $s=1$。平移 $T$ 后
$$
        A=b+cT^d,\qquad \frac{\lambda}{W}=
                 \frac{c^{m-1}}{d k_m h}T^{(m-1)d+1},
             \qquad c\ne0,\quad d\ge1 .
$$
写 $s=r/W$，则
$$
      z=b+cT^d(1-s^2),\qquad
                u=h\,B_m(s)/(z-b)^m.
$$
这复得 [G6579](../double-origin-20261231/eliminated99.md) 的表达式。这里从二次底和非空主部推到该式仍须排除 $P\ne0$ 与主部共存。
