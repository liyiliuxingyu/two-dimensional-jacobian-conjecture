# 一次投影的补线中至少有一条普通线

## G4327a　单位环面就是公共开集

由 G4326 只余 $d=1$。平移和缩放 $x$，把 $A_0$ 中次数至少 $j$ 的项吸收，得到
$$
 \begin{aligned}
  &f=a^j w+g_0(a),\qquad \deg g_0<j,\quad g_0(0)\ne0 ,\\
  &x=\lambda w+P(a),\qquad \lambda\ne0,\quad \deg P=n-j\ge1 .
 \end{aligned}
$$
于是倒置 $a,f$ 后的环就是 $\mathbb C[a^{\pm1},f^{\pm1}]$。如 G4292，$1+\mathcal J$ 中本原字符的每个非零水平都既约。$F_0^\iota\mathcal J=F_0$ 与 $F_0\mid 1+\mathcal J$ 给 $(1+\mathcal J)/F_0$ 为非零常数，故没有共同补线，且 $\eta+\iota^*\eta$ 正比于 $\Omega$。

## G4327b　先确定哪一条是普通线

$X$ 满射到 $t$ 底，故至少一条 $B_i$ 为普通线。取 $K\ge1$ 时，沿两条补线 $a$ 的极阶分别为 $K,L$，$f$ 有限，$w$ 为零。故
$$
                   R_1=(n-j)K,\qquad R_2=(n-j)L .
$$
由 $e_1 L=(K+1)e_2$ 及 $e_2\ge mR_2$ 得 $e_1>mR_1$。所以 $B_2$ 普通。

若 $K=0$，由 G4322，$R_1=1$，且 $L=1,\ e_1=e_2$。$R_2=n-j\ge1$。若 $B_1$ 普通，则 $e_2=m\ge mR_2$，仍有 $B_2$ 普通。若 $B_1$ 为真轴，结论直接成立。
