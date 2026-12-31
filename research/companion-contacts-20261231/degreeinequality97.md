# 公共分母的纵次数至少按域次数增长

## G6410a　指标估计

用 G6409 的混合交数和 Hodge 指标定理，
$$
               (r')^2\ge r\,n r',\qquad
                  \boxed{\quad r'\ge n r .\quad}
$$
由于 $r'>0$，可以约去这个量。等号当且仅当 $Q'\equiv nP$ 数值等价。确实与具有正平方的类正交的子空间负定，比例由混合交数确定。

这条不等式允许 $R$ 一次。$R$ 非一次时 $r=2\delta(C_F)$，因而在 [G6341](../conjugate-traces-20261231/strictpairs96.md) 的范围内，若上层已经有 $k>E$，则
$$
      \sum_{\{a,b\}\in\mathcal P_{F'}\setminus\mathcal P_F} I_{ab}
                    \ge(n-1)\delta(C_F) .
$$
这同时利用了两层的全部一般竖线截面，强于只用分母整除给出的正差。

## G6410b　等号先消去不定点

若取等，$p$ 收缩的每条曲线都被 $q$ 收缩，因为 $Q'\equiv nP$ 且 $\mathscr A'$ 充足。$p$ 各纤维连通，故 $q$ 在每个纤维上恒定。于是图像 $(p,q)(X)$ 到 $T$ 固有、拟有限且双有理，因 $T$ 正规而同构。得到态射 $\phi:T\to T'$。

反过来，存在态射本身尚不保证取等。等号还使 $\phi$ 不收缩任何曲线，因为 $\phi^*\mathscr A'\equiv n\mathscr A$。故 $\phi$ 是次数 $n$ 的有限满射。
