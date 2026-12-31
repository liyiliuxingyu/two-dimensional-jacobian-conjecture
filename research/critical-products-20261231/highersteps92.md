# 换问较大不可分解次数

## G6010a　不用假设它是最小次数

设 $m$ 是环元次数，$d>1$。按 [G5715](../outer-parity-20261231/secondprimitive88.md)，$s_i=m$ 对每个 $i\ge2$，且 $(m,d)=1$。确实 $m$ 在 $\langle q,m\rangle$ 中不可分解，所以必须是某个 $R_i$。$Y$ 及 $R_1$ 均不能给出它。又 $R_i=s_i d_{i+1}$，故 $i=\ell$。若 $i>2$，则 [G5875](../cubic-minors-20261231/residueclasses90.md) 中对 $s_i=m$ 的组合只能来自 $s_{i-1}=m$。第二层可由 $D/d_2=m$ 给出。于是
$$
    R_1=qd,\qquad R_i=m d_{i+1}\quad(2\le i\le\ell).
$$
此时 $2\delta=(m-1)(qd-1)$，由 G6008 的求和立得。$qd<m$ 时真正最小次数是 $qd$。

## G6010b　稀疏的精确等式

记 $G_1=X,\ G_2=K(X,Y)$，另令 $Z_1=Y,\ Z_i=G_i$ 对 $2\le i\le\ell+1$，其中 $G_{\ell+1}=\Phi$ 为原曲线的首一方程。则有多项式恒等式
$$
             Z_{i+1}=P_i(X,Z_i)-a_i Z_{i-1},
                   \quad a_i\ne0,\qquad 2\le i\le\ell .
$$
赋 $X$ 权 $qd$，$Z_i$ 权 $m d_{i+1}$，则 $P_i$ 的最高权项为 $Z_i^{e_i}$，其余全严格低于 $m d_i$。下一节从有界幂基证明该式，其中 $Z_1$ 特意取成高坐标。
