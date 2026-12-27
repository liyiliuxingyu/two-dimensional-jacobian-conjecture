# 临界尺度排除的一种最高次数

## G588a　临界方程

设 (587c) 及其末尾所列条件成立，且 $\alpha,\lambda$ 至少一者非零。则
$$
                           \deg P\not\equiv2\pmod3 .           \tag{588}
$$
反设 $n=\deg P\equiv2\bmod3$，故 $n\ge2$ 且 $\deg(P'+\alpha)=n-1$。若 $A=0$，等式变成 $zP(P'+\alpha)=\mu z^3$，左侧次数 $2n\ge4$，矛盾。若 $A\ne0$，置 $d=\deg A\ge2$。由于 $4d>d+2$，比较次数给 $2n=4d$，即
$$
                 n=2d,\qquad d\equiv1\bmod3,\qquad d\ge4 .
$$

## G588b　只取一个剩余类

在剩余域的代数闭包上分解
$$
  P=p^3+z q^3+z^2 t^3,\qquad A=u^3+zv^3+z^2 s^3 .
$$
按最高次数的剩余类，
$$
                       \deg t=(2d-2)/3,\qquad \deg v=(d-1)/3.
$$
取方程中所有三的倍数次项。$P'=q^3-z t^3$，故 $zP(P'+\alpha)$ 的这部分只剩 $\alpha z^3t^3$，两项 $z^3q^3t^3$ 正负抵消。对 $A^4$ 用 $A^3 A$，得到
$$
          A^3 u^3+z^3(\alpha t^3+\lambda v^3-\mu)=0 .
$$
第一项若非零则次数至少为 $3d$，而第二项的次数至多 $2d+1<3d$。所以 $u=0$ 且 $\alpha t^3+\lambda v^3-\mu=0$。但 $\deg t>\deg v>0$，先得 $\alpha=0$，再得 $\lambda=0$，矛盾。这样也覆盖了只有混合项保留的情形。
