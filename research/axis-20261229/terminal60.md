# 每张终式图给出一个三分歧值有理函数

## G3417a　不追加次数差假设

按 [G3050](../local-fibres-20261227/basepositive56.md) 和 [G3053](../local-fibres-20261227/baseglobal56.md)，有 $t$ 张终式图，每张均可写为
$$
   x=c+s^{-p},\qquad y=\delta s^{3p}+s^{2p+q}w .
$$
在 $s\to\infty$ 时两个目标最高项为 $s^p H(w),s^q K(w)$，次数分别为 $pm,qm$，满足
$$
             pHK'-qH'K=-p,\qquad qm=pd+1,\qquad m=d+W .
$$
这组恒等式来自终式首项及外积，对每张图单独成立。由 $s\mapsto\zeta s,\ w\mapsto\zeta^{-q}w$，$\zeta^p=1$，知
$$
               H(w)=H_0(w^p),\quad K(w)=w K_0(w^p).
$$
$H_0,K_0$ 次数为 $m,d$。首项恒等式排除共同根、重根和零常数项。此处零常数项指 $H_0,K_0$，$K$ 本身在零点确实为零。

## G3417b　完整的轮换表

令 $z=w^p,\ D_*=qm,\ \ell=m+d$。定义
$$
          L_i(z)=\frac{H_0(z)^q}{z K_0(z)^p}
                           =\frac{H(w)^q}{K(w)^p} .
$$
下标 $i$ 记图号。此有理函数次数 $D_*$，在零值上有 $m$ 个指数 $q$，在极值上有 $d$ 个指数 $p$ 和一个指数一。对 $w$ 求导得 $pH^{q-1}/K^{p+1}$。故其他有限非零 $w$ 处没有分歧。无穷处极限为非零常数 $\gamma_i$，导数的首幂为 $w^{-m(p+q)}$ 的非零常数倍，故在 $z=\infty$ 的局部次数为
$$
                     \frac{m(p+q)-1}{p}=m+d=\ell .
$$
因此第三个分歧值 $\gamma_i$ 只给一个 $\ell$ 轮换，另有 $D_*-\ell=(q-1)m-d\ge W$ 个不动点。
