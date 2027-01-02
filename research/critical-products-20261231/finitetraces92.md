# 所有极部都作用在同一有限代数上

## G5978a　把乘数带回正规化

记
$$
     D=\mathbb C[u]/(t'(u)),\qquad
     D_0=\operatorname{im}\big(\mathbb C[x,z]\to D\big),
               \qquad (x,z)\longmapsto (X(u),Y(u)).
$$
有 $\dim D_0\le q-1$。若 $h$ 在 $D_0$ 上为零，则 $t'(u)\mid h(X,Y)$，特别整除 $h(X,Y)Y'^2$。用 [G5810](../cubic-minors-20261231/conductor90.md) 得在 $\mathcal B_S$ 中 $h\Phi$ 整。具体地，在取商 $x=R(t)$ 后 $h$ 变为 $h(R,z)$，分子是该乘数乘最小方程对底导数的平方，故为零。于是所有 $r_\alpha$ 都经 $D_0$ 分解。

这是利用参数导子的充分条件。若某个 $h\Phi$ 整，没有反向声称 $h$ 在 $D_0$ 上为零。

## G5978b　不同极点的泛函独立

因 $\mathbb C[R,S]=\mathbb C[t]$，有多项式 $L$ 使 $L(R,S)=t$。置 $b(x,z)=L(x,K(x,z))$。在 G5977 的特殊纤维内
$$
        (R(\alpha)-x)\xi_\alpha=0,\qquad
        (b-\alpha)\xi_\alpha=0 .
$$
第一式由 $(R-x)\Phi$ 无极点得到，第二式再用 $K=S(\alpha)$。故
$$
     r_\alpha(xh)=R(\alpha)r_\alpha(h),\qquad
     r_\alpha(bh)=\alpha r_\alpha(h).
$$
这些是同一线性算子的不同特征值的非零特征泛函，必线性独立。也可在 $b$ 上逐点用插值多项式分开。未假设 $R$ 在这些点取互异值。
