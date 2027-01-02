# 最小参数的退化尾项

## G7614a　为什么只剩第一个和

若 $r=2$，$k=3$，则 $L=3=k$。[G7608](toprational112.md) 给 $h^L=A+O(p^{-4})$。因 $A$ 为多项式且在零有单零，
$$
            (\sigma_1,\ldots,\sigma_5)=([p]A,0,0,0,0).
$$
这与 [G7611](secondresidues112.md) 的五个分式和一致。特别 $\sigma_1$ 是单位。[G7612](clearcolumn112.md) 的第六列在该参数下只用这一常数与 $w_0,\ldots,w_4$。

## G7614b　用模十九的实际矩阵检验

按 [G7533](../quadratic-edge-20270102/firstdet111.md) 的两个同态，以 [G7613](lowermoments112.md) 的剩余环乘法分别求迹。两组结果是
$$
                 (13,0,0,0,0),\qquad(6,0,0,0,0)
                     \qquad\text{于 }\mathbb F_{19}.
$$
[moments112.py](moments112.py) 另用 $D^3$ 除以 $A$，比较商的头两项低次系数与余式展开的前三个负次系数，再和形式幂递推相核。这里 $k=3$ 给出简化原因。$k>3$ 时 $L\ne k$，不能再把后四个和全设为零。
