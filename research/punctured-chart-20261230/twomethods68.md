# 比较整个矩阵而不只比较消元结果

## G4099a　把四行写成同一分母

用 G4090 的四行 $j,\lambda,r,v$。在第 $i$ 层，取 $k=i-j\ge0$，相应项正是
$$
       \lambda\, T_k\, F^{4-v-k}\,\frac{A_r}{F^4},
                         \qquad \delta=\alpha_j .
$$
此处 $k$ 是层差。检查第 $i=2,3,4,5$ 层所用系数，最大偏移分别为 $2,2,3,4$。多项式部分的次数至多 $8-2v-k$，加偏移均至多十。因而 G4097 的十一项足够。

对最后的自由参数分别取一和零。两行在这两点的值为 $(r+s,s)$ 和 $(u+v,v)$ 时，其行列式是
$$
                    (r+s)v-s(u+v)=rv-us .
$$
所以不必先独立求出三个斜率。

## G4099b　实测与边界

[moment68.py](moment68.py) 由上述递推重新生成两式，只从 [bareiss68.py](bareiss68.py) 导入待比对的两个整数矩阵。在 $\mathbb Q(h,u)$ 上逐式相等，两个 $8\times6$ 矩阵的全部九十六个系数相合，见[日志](moment.log)。此前的几何输入没有参与这次检查。

[LayerRecurrence.lean](LayerRecurrence.lean) 检查九条局部命题，包括次数乘子的严格性、降指数的线性消元、递推中解出末项及行列式相等，见[日志](layerrecurrencelean.log)。未在 Lean 中建立形式级数的留数理论。
