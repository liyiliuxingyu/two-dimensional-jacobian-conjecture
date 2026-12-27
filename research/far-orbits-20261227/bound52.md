# 从剩余解的零点扣除全部交长

## G2321a　两类仿射式的区别

在 $C'$ 上令 $f=w-\lambda(t)$。它不在任何分量上恒零。对 $C'$ 上 $w/t\to c$ 的远支，记
$$
               E_\lambda=\sum \operatorname{ord}_{1/t} f\ \ge0 .
$$
每一其余远支给一个简单极点。每一近支在 $c\ne1$ 时给 $N$ 阶极点，在 $c=1$ 时趋于 $-b_0\ne0$。由 [G2070a](../axis-defect-20261226/zeros49.md)，
$$
    \boxed{\quad \tau+E_\lambda+R_c
               \le M-1-Nn{\bf1}_{c=1} .\quad}               \tag{2321}
$$
事实上右边减去 $R_c+E_\lambda$ 正是各正规化有限零阶之和，$\tau$ 是这些零点中必须留给图上交点的长度。计 $R_c$ 时已包括 $C$ 的 $v$ 个远标号，不能再扣一次。

## G2321b　非负余量

代入 (2320a) 及 $p=ar+i$ 得
$$
 \begin{aligned}
  1+Nn{\bf1}_{c=1}+E_\lambda+(R_c-v)
    &\le M-v-\tau\\
    &=(a-v)(q-rv)-iv+2vV-mV^2 .                             \tag{2321a}
 \end{aligned}
$$
特别用 $2vV-mV^2\le v^2/m$，右端至多为
$$
                       (a-v)(q-rv-v/m).
$$
故 $v<a$。若 $v=b$，后一界变为 $(a-b)/m$，因为 $q-rb=j$ 且 $b=mj-1$。此时必须 $a-b\ge m$，还须有 $c^q\ne1$。这里最后的次数界还能用第二图的分解改进。
