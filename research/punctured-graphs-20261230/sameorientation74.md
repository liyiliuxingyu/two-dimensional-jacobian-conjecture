# 每个方向只用一个缺点阶比

## G4539a　有限缺点都在另一条补线上

由 G4538，$C_f$ 的全部有限缺点位于 $B_f$，其上的 $A$ 趋向相同。若 $k>0$，趋零根数 $Q+k>0$，故没有趋无穷的根，$p=k$。若 $k<0$，趋无穷根数 $p-k>0$，故 $Q=-k$。由 G4532 的首末系数，
$$
 \begin{array}{c|c|c}
      & (s,t)&\text{非零阶的整除}\\ \hline
 k>0 &(0,t),\quad t>0 & d\mid bt\\
 k<0 &(s,0),\quad s>0 & d\mid bs .
 \end{array}
$$
复核整除时，记 $S_f=\operatorname{ord}_{B_f}A$。每个缺点附近 $A^b/g^{S_f}$ 是单位。按 $z$ 的零阶求和，根乘积在 $z=0$ 的阶为 $t-s$，故 $b(t-s)=d S_f$。缺点数不必为一。

## G4539b　根乘积的另一端

置
$$
                 \ell=j+t-s,\qquad h=\gcd(d,\ell),\qquad D=d/h .
$$
$h>0$ 且 $\ell=0$ 时 $h=d$。所有根在 $z=\infty$ 来自同一星点，因根乘积为常数乘 $(z-p_0)^j z^{t-s}$，每个根的相对极阶是 $\ell/d$。$\ell$ 可以为负。设
$$
       K=s+p\ell/d=t+j-Q\ell/d .
$$
当 $k>0$ 时 $K=p(j+t)/d>0$。当 $k<0$ 时 $K=j(p+rs)/d>0$，用到 $Q=rj$。这里不能只由 $\ell$ 的符号判断 $K$ 的正负。
