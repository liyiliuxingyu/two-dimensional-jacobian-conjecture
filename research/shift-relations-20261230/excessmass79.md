# 选择一个额外的阶乘参数

## G4931a　带权和

定义
$$
      \sigma=\sum_{a_i>0}m_i\delta_i=\sum_{a_i<0}m_i\delta_i .
$$
$\lambda$ 恰为 $l\sigma$ 加上固定不动坐标的贡献和全部 $\delta_i A_i$ 的和。因此 $l\sigma\le2$。把方向反过来并相应地交换端点，可设 $x\ge y$。设
$$
                  k=\sigma-x,\qquad h=\sigma-y.
$$
两边的总个数 $\sum_{a_i>0}m_i=\sum_{a_i<0}m_i$ 相等。若等于一，则两个不同的平移量相等，矛盾。故 $0<k\le h<\sigma$。当 $l\ge2$ 时，$\sigma\le1$。

## G4931b　对参数作加权平均

在负组的每个因子 $(\alpha)_{l-j}$ 上赋权 $\delta_i$，先去掉 G4930 取出的那个 $(l-j)!$。余下权重和为 $h$。在单个坐标内，所有参数都至多 $1+A_i/m_i$。故
$$
 \sum_{\text{负组余项}}\delta_i\alpha
       \le h+\sum_{a_i<0}\delta_i A_i\le h+2-l\sigma .
$$
至少有一个剩余因子满足
$$
               \alpha>0,\qquad \alpha h\le 2-l\sigma+h\le2-lh+h.
$$
正因为用的是加权平均，不需逐个给 $A_i$ 设上界。下面将把此因子最先作用于二项式。反转系数只会把非零根换成倒数。
