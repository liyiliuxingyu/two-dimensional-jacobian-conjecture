# 临界像上只有近支时的有限交数限制

## G2067a　先不假定各支互不相交

取 $\mathscr C_{\mathcal B}$ 中只有近支的一条分量，略去下标，写 $v=0,\ u\ge1,\ A=A_C$。则
$$
       P=V=A+u,\quad D=d(A+u),\quad \ell=u .
$$
[G349c](../orbits-20261220/remote21.md) 已推出 $w=-\Phi(t)$ 恒成立。G2061 现在成为
$$
     \boxed{\quad 2g+2\delta_{\rm fin}=
        (u-1)(du-2)+2A(du-1)-mA(A-1).\quad}                \tag{2067}
$$
右侧必须非负。与 G349c 的上界相比，这条式子把有限处包含不同像参数的局部支交数也计入。

另有一个直接的线性界。写 $\Phi=\sum_{j=1}^N \phi_j T^j$，令
$$
       l=\max\{j<m:\phi_j\ne0\},\qquad s_0=m-l .
$$
集合非空。否则 $\Phi$ 被 $T^m$ 整除，$w=0$ 在第二图可补成 $Z=\Phi/T^m$，给出 $\mathcal S$ 中一条完整的射影直线。两个正则目标坐标在它上面必为常数，违反有限性。

## G2067b　一个在两图上都正则的函数

置
$$
        U_*=Z-\sum_{j\ge m}\phi_j T^{j-m}
            =L^m w+\sum_{j<m}\phi_j L^{m-j}.
$$
在 $\mathcal A$ 上恰有 $s_0$ 阶零。在每个近支，$L^m w$ 有 $d$ 阶极，其他项均无极。因此 $U_*$ 在 $C$ 上不恒零，只有这些极点。得
$$
                           s_0 A\le du .
$$
同一证明在有远支时也给 $s_0 A_C\le du_C+\sigma h v_C$，由 (2054) 的远支上 $Z$ 的极阶得到。这里的 $s_0$ 取决于实际过渡式，不能一律取 $m$。
