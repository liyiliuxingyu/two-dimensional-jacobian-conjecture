# 任意次数的多项式余项

## G6732a　次数只在一条同余类中

设 $G=u-u_*$ 非零。由 G6731 和面积式，$\mathcal DG$ 与 $r$ 无关。故 $G$ 的最高次 $ai+1$ 的系数对 $A$ 的导数为零，因它对 $\mathcal DG$ 贡献的最高可能次数为 $ai+a$，无其他项能抵消。以
$$
                 I_i(z,r)=\int_0^r(z+s^a)^i ds
$$
消去它。确有 $\mathcal DI_i=A^i$，且代回 $z=A-r^a$ 后，最高次系数为 $\int_0^1(t^a-1)^i dt\ne0$。每次消项后仍满足相同旋转律。于是唯一地有 $G=\sum_i p_i I_i$，$p_i\in\mathbb C$。

## G6732b　下降和总面积

令 $P(X)=\sum_i p_i X^i$。若 $\lambda\notin\mathbb C(T)$，取其非平凡共轭 $\eta\lambda$。换片固定 $w,z,u,u_*$，而 $I_i$ 均乘 $\eta$，故 $G=0$。反之 $P\ne0$ 迫使 $\lambda\in\mathbb C[T]$。因 $df\wedge dz=(\mathcal D f)dr\wedge dA$，有
$$
          1=\lambda A'\left(P(A)+
                 \sum_{b,j} k_{a,j} h_{bj} W_b^{-aj-1}\right).
$$
这条公式在 $S$ 为空时也成立。以下分别给出两类解，二次时已由 G6705 排除混合情形。
