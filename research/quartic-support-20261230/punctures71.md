# 两图漏点按补线分别计数

## G4292a　一般的相交规则

设 $B_i$ 不属于 $E$。则 $\iota B_i$ 含在 $Z\setminus\mathcal U$，必为某一 $B_j$，且 $\iota B_j=B_i$。所以补线中未在分母出现的部分在对合下置换。对 $i\in E$，$\iota B_i$ 与这些线均不交，因为作一次对合后是两条不同的补线。于是
$$
         \iota B_i\setminus\mathcal U
              =\coprod_{j\in E}\big(\iota B_i\cap B_j\big).
$$
右侧按集合计，允许切触。这些点恰是曲线 $p_i=0$ 在其仿射直线 $\iota B_i$ 中的缺点。

## G4292b　回查一次加三次

在 [G4280](../axis-contact-20261230/linearx70.md) 的环面情形，$1+\mathcal J=1+C v^{g_*}$，$v$ 为本原字符。因为 $v-\delta$ 在环面既约且在原平面上不含边界因子，它在平面也既约。若 [G4012](../conjugate-axis-20261230/fixedfactor67.md) 中 $F$ 含其中 $k$ 个因子，这些水平集逐点固定，故 $v^\iota/v$ 在各水平集都等于一。由 $v^\iota=C'/v$，每个入选的因子在对合下变为自身乘常数除以 $v$。

因 $F^\iota\mathcal J=F$，必有 $k=g_*$。于是 [G4013](../conjugate-axis-20261230/constanttrace67.md) 排除全部共同补线。剩下 $B_1,B_2$ 中，$B_1$ 为真轴由 [G4281](../axis-contact-20261230/torusweights70.md) 的严格不等式得出。$X$ 中 $t=\beta$ 非空迫使 $B_2$ 为普通线。
