# 三阶时常数偏差强制对称

## G1212a　先排除两个最高次

当 $u=3$，$\deg d=3,\ \deg f=6$。置 $l=e-d$。由
$$
                   0=l f+d j+Tf
$$
得 $\deg l\le1$，且 $[x]l=-[x^4]j$。在 (1211) 中用 $d^2=f-j$ 得
$$
             A T d-(C+W)j+Cld+\eta_* d\equiv0\pmod f .
$$
左边次数至多四，故恒为零。读四次项得 $(2C+W)[x^4]j=0$。由 G1209，$\deg j\le3$ 且 $l$ 只能是常数 $\delta$。所以
$$
             j=b_* d+\lambda T d,\qquad
                  \lambda=A/(C+W)\in(0,1).                   \tag{1212}
$$

## G1212b　算子的特征多项式

再代回第一式，得到
$$
    d\big((b_*+\delta)d+(\lambda+2)Td\big)
                                    +\delta j+Tj=0 .
$$
因 $\deg(\delta j+Tj)\le3$，括号内至多为常数。若 $P=0$，最高项迫使 $b_*+\delta=0$，剩下 $Td$ 的次数二不可能。故 $P\ne0$，将算子零点取为原点，$T=P x\partial_x$。最高项给 $b_*+\delta=-3P(\lambda+2)$，故 $x d'-3d$ 为常数，即 $d=x^3+z$。由 (1212) 即得 (1211a)，且
$$
             j=b d+j_0,\qquad
                j_0=-\lambda P_0 z,\qquad P_0=3P .           \tag{1212a}
$$
这里 $b=b_*+\lambda P_0$。
