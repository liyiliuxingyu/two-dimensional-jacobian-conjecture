# 最高边的符号由两个坐标环交叉核对

## G7521a　用 P 的一次平移重算

记 $H,K$ 分别是第三张图中 $P^2$ 的 $F$ 系数与 $P$ 的 $G$ 系数。由 $P=-q^3(z-z_0)$ 直接得
$$
        M=3 q^9 f z_0+q^6 H,\qquad
                     U=-2 q^6 g z_0-q^3 K ,
$$
其中 $f,g,H,K$ 都在 $t=1/q$ 取值。因此 [G7506](homogeneity111.md) 的两个上界分别来自 $q^6H$ 和 $-q^3 K$。同时
$$
   m_6=3(f_3-d f_2+B f_1)+H(0).
$$
这给 [G7520](gaugetest111.md) 的两种规范化的换算常数，不需假定它等于零。

## G7521b　反序微分与低项

[形式文件](LayerConflict.lean) 中 $\mathrm{reverseEdge}$ 检查 $q^{12}(3fg'-2f'g)=-C$ 到 $3AD'-2A'D=-Cq$ 的代换，前后两种导数的变量按 [G7502](checktop111.md) 区分。$\mathrm{moveCubic}$ 和 $\mathrm{moveQuadratic}$ 直接展开平移后的各项。$\mathrm{removeG}$、$\mathrm{removeJac}$ 对应 [G7520](gaugetest111.md) 的第一步。

两张图之间的反演与行列式已在 [G7473](../mixed-primitives-20270102/thirdjac110.md) 手算。这里的标量比较可检验符号和次数，没有取代原线与低重根上的正则性证明。
