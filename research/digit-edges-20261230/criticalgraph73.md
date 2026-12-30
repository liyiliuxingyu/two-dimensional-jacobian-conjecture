# 两条曲线确定的临界集

## G4507a　两种精确恒等式

将 $g$ 除以 $U$，写成 $g=(b-d)w+T(b)$。在 $f=0$ 上，
$$
              b^L g=(b-d)D+b^L T(b)
$$
为单项式，$d\ne0$ 时零端阶为零，$d=0$ 时阶为一。因此在整个平面上分别有
$$
 \begin{array}{ll}
       b^L g=(b-d) f+\kappa, & d\ne0,\\
       b^{L-1}g=f+\kappa, & d=0,
 \end{array}
                   \qquad \kappa\ne0 .
$$
第二行已在多项式环里约掉公因子 $b$。若保留未约式，右端最后一项就是 $\kappa b$，不能把它当作常数。

## G4507b　不变性的来源

在 $gf\ne0$ 上，$d\log f\wedge d\log g$ 由对合拉回后乘 $\det M=-1$。故其零集保持不变。取 $df\wedge dg=J_1\,db\wedge dw$，利用 $f_w=b^L$，将上面两式分别微分后与 $df$ 作外积，得
$$
        J_1=\begin{cases}
             L b^{L-1}g-f,&d\ne0,\\
             (L-1)b^{L-1}g,&d=0 .
             \end{cases}
$$
在第二行，若从 $b^L g=b f+\kappa b$ 开始，导数中有 $\kappa\,db$，故实际结果为 $L b^{L-1}g-f-\kappa$。漏掉末项会误报一个非零定值的临界水平。
