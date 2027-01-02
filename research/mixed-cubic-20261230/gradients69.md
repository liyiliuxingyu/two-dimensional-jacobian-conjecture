# 在光滑点比较两个梯度理想

## G4190a　只用一个轴

在 $R_i$ 的光滑面点取局部参数 $x,s$，其中 $x=0$ 为真轴，$s$ 沿轴为平移后的参数。记 $m=m_i$，则
$$
     \mathcal O=\mathbb C[[s,x]],\qquad
       V_xU_s-V_sU_x=x^m\varepsilon,\quad\varepsilon\in\mathcal O^* .
$$
这来自外积的整个零除子，因没有第二条真轴经过此点。写 $I_F=(F_s,F_x)$，$F=V,U$。二者都含 $x^m$。又 $F_s|_{x=0}$ 表示沿轴的导数，作为级数非零。故梯度理想余长有限，记
$$
                        \mu_F=\dim_\mathbb C\mathcal O/I_F .
$$
若 $dF$ 在该点非零，$\mu_F=0$。以下只用这个代数定义。

## G4190b　有限秩模块

令 $A=\mathbb C[[s]],\ K=\mathbb C((s))$。在 $B=A[x]/(x^m)$ 中，$I_F$ 的像 $M_F$ 是满秩 $A$ 子模。确实乘 $F_s$ 在基 $1,x,\ldots,x^{m-1}$ 上呈三角形，对角都是 $F_s$ 沿轴的非零级数。因此 $F_s$ 在 $K[x]/(x^m)$ 中可逆，且 $\dim_\mathbb C B/M_F=\mu_F$。

在该系数扩张中，取 $\lambda=V_s/U_s$，外积关系给 $V_x=\lambda U_x$。从而 $M_V=\lambda M_U$，这是生成元对应下的 $A$ 模等式。
