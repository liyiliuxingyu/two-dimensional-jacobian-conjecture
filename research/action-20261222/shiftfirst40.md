# 先作有限平移再比较首项

## G1303a　排除严格不等式

假定 $\gamma< k/n$。令 $p=1-k/n$，按 (1299a) 有
$$
 \begin{aligned}
     X&=\phi(u)+u^{k-n}\big((k/n-\gamma)c z^\gamma+O(u)\big),\\
     R&=u^{k-n}\big(-\gamma c z^{\gamma-1}+O(u)\big)
 \end{aligned}
$$
其中 $\phi$ 收集下标小于 $k$ 的常系数项。在 $P(R,S)$ 一侧，按 G1301a 取 $M=\max(pi-j)>0$。最早项系数中 $z$ 的各幂为
$$
             (\gamma-1)i+j=(\gamma-k/n)i-M ,
$$
均负且互异，故不消失。

在另一侧写 $P(\phi(u)+u^{k-n}T,u^n)=\sum u^m f_m(T)$。最早非零多项式 $f_m$ 代入 $(k/n-\gamma)c z^\gamma$ 后仍非零，只含 $z$ 的非负次幂。因此两边不可能相同。这一步允许 $P$ 在平移曲线上原来的最高权部分消失。必须保留平移之后的第一个非零多项式，不能只比较原多边形的一个顶点。

## G1303b　分离的两项

故 $\gamma=k/n$，(1299) 的第 $k$ 项为 $c S^{k/n}$，不贡献 $X$。第 $r$ 项为 $C_r Y^{r/n}$，不贡献 $R$。于是两个横坐标都在该点发散，但极阶不同。再由 G1300a 和 (1302) 得
$$
                   m_Z\ge n-r,\qquad m_{Z^\top}\ge n-k .
$$
两边的首项在各自源点的高度上具有常数系数。
