# 删除一条直线把重根模型变成二次曲线模型

## G6556a　构造相反方向的态射

在 G6534 的覆盖 $\pi:S\to S^-$ 之外还有一个反向态射
$$
 j:S^-\longrightarrow S,\qquad
           (D,u,T)\longmapsto (z',u',Z')=(T,4u,1-2Du).
$$
由 $T^2=D(1-Du)$ 确有 $(Z')^2=1-(z')^2u'$。若 $u'=0$，则 $Z'=1$。故其像避开
$$
                \mathcal L=\{u'=0,\ Z'=-1\}\simeq\mathbb A^1.
$$
这条直线按 $z'$ 参数化，与 $z'=0$ 的两个特殊纤维分量都不同。

## G6556b　把反函数的两个分母分开

在 $S\setminus\mathcal L$ 上令 $u=u'/4,\ T=z'$，并令
$$
      D=\frac{2(1-Z')}{u'}\quad (u'\ne0),\qquad
      D=\frac{2(z')^2}{1+Z'}\quad (1+Z'\ne0).
$$
两开集覆盖，相交时由 $S$ 方程相同。代回得 $T^2=D(1-Du)$，且与 $j$ 两次复合均为恒等。因此 $j$ 是开浸入。另由 $2T\,dT=(1-2Du)dD-D^2du$，
$$
               j^*\frac{du'\wedge dz'}{Z'}
                        =2\,\frac{du\wedge dD}{T}.
$$
该式也在每个分母消失处由正则延拓成立。这里从两种分支的显式坐标核对，下一章说明与已有曲面自映射的关系。
