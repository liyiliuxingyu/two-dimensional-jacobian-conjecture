# 单一特殊分歧点强制整除

## G520a　从中间曲线拉回

令 $C$ 为 $\mathbb C(X,Y)$ 的光滑完备曲线，$\pi:\mathbb P^1_z\to C$ 的次数为 $\delta$。$G$ 由 $C$ 上的 $G_0$ 拉回。则
$$
                         \delta\mid Sm-1,\qquad \delta\mid pq .
                                                               \tag{520}
$$

先证 $G_0$ 在零极以外一定有分歧。否则记 $n_0=\deg G_0$，零点与极点的不同点数分别为 $l_0,l_\infty$。Riemann–Hurwitz 公式给
$$
                         2g(C)-2=-l_0-l_\infty .
$$
因此各恰一点，重数都为 $n_0$。拉回后 $n_0$ 同时整除 $p,q$，只能为一。但若 $n_0=1$，则 $\delta=pqm$，而 $\delta\le\deg X\le qm$，矛盾。

所以 $G_0$ 有一个分歧点，其值有限非零。该点经 $\pi$ 的每个原像在 $G$ 下都分歧，由 G519b 只能是 $z=\infty$ 一个点。故 $\pi$ 在此处全分歧，$\delta$ 整除 $Sm-1$。又 $\delta\mid pqm$，且 $\gcd(m,Sm-1)=1$，故 $\delta\mid pq$ 及 $\gcd(\delta,m)=1$。

## G520b　大于一的覆盖只能同时识别一个根

由 (519a)、(520)，
$$
        \delta\mid s_\Phi+s_\Psi-1,\qquad
                         s_\Phi+s_\Psi\le m .                  \tag{520a}
$$
若 $\delta>1$，至少有一个公共根。若 $\delta\ge m$ 且 $\delta>1$，恰有一个。即使 $\delta=1$，只要 $a_0<q$ 或 $b_0<p$，也有
$$
     \boxed{\qquad W=c(z-z_0)^m,\quad
                     \Phi(z_0)\Psi(z_0)=0 .\qquad}             \tag{520b}
$$
确实 G519b 保证所有根都公共。又 $a_0\le q-1$ 时，$(q-1)m\le qm-s_\Phi=\delta a\le\delta(q-1)$，故 $\delta\ge m$。$b_0\le p-1$ 时同理。若 $\delta=1$，则 $m=1$，仍得结论。若 $\delta>1$，用 (520a) 即可。

对于只知道中间域次数却尚未算 $s_\Phi,s_\Psi$ 的情况，(520) 还给出无条件下界
$$
            a_0\ge\frac{(q-1)m}{\gcd(pq,Sm-1)},\qquad
            b_0\ge\frac{(p-1)m}{\gcd(pq,Sm-1)} .
$$
本章只选定一个符合 G519a 的组，不要求先排除远组干扰。
