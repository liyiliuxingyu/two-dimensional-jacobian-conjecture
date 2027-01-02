# 留下一个常数和一个二维空间

## G7356a　三次提升的自由度

由 $\deg a_3\le3$，$a_3=A_3+r h$，某个 $r\in\mathbb C$。用 [G7352](tworanks109.md)，$\mathcal V_3$ 的约化核恰有一维，且其中的每项为 $h$ 的常数倍。所以在 $f=0$ 的条件下 $A_3$ 自己也属于 $\mathcal V_3$。后续消元只需必要性，即存在这个 $r$。

## G7356b　第五项的两种解释

差 $a_5-A_5$ 属于 $\mathcal V_5$ 且被 $h$ 整除。若它写为 $\mathcal L_{10/3}(U)$，由 $H$ 可逆得 $h\mid U$。对任意 $V$ 有
$$
                   \mathcal L_b(hV)=h\mathcal L_{b-1}(V).
$$
除去 $h$ 后次数至多二，且 $10/3-1=7/3$。反过来 $h\mathcal V_2$ 的每个元素都在核中。因此
$$
                 a_5=A_5+hW,\qquad W\in\mathcal V_2 .
$$
另一检查是 $\dim\mathcal V_5=5$，取值秩为三，核恰有两维。若只保留 $hH$ 方向，会少掉 $hW_2$，其中 $W_2$ 见 [G7351](imagecolumns109.md)。下文同时消去两个方向。
