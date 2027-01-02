# 用倒数纤维坐标读取多项式

## G4572a　两个平面变换公式

置 $S=1/A,\ D=2t-n=2+w,\ E=t-n$。三组中 $E$ 依次为 $1,1,0$。由 G4571，
$$
 \begin{split}
      B&=(z-1)S^3-p_1 S^2-p_2 S,\qquad
                     P(A)=1+p_1 A+p_2 A^2 ,\\
      z'&=1/z,\qquad S'=-z^D S-z^E h(z).
 \end{split}
$$
每个 $Z$ 上正则函数在 $S,z$ 上都是多项式。因为在 $S\ne0$ 上由原平面即得 Laurent 表示。$S=0$ 一般点处，$z$ 为一般值，$S'$ 有非零有限极限，故 $A',B'$ 有限。把该正则函数改在第二张平面表达，就知 $S$ 的负次部分为零。这里未断定 $S,z$ 给出整个 $Z$ 的平面坐标。

## G4572b　两个系数

由 $m=1$，在这张有理图上有
$$
  \omega=C_{19} L(S,z)dS\wedge dz,\qquad
              L=S x=\alpha+S P_0(B),\qquad
                   H_{\omega}=\iota^*\omega/\omega=z^w L(S',z')/L(S,z).
$$
最后的因子是 $S',z'$ 关于 $S,z$ 的行列式。另有 $\Omega=C_{20}(z+1)^w dS\wedge dz$，由 G4570 与 $\eta$ 正比于 $S\,dS\wedge dz$ 得出。

在 $E=0$ 的第三组，$z$ 沿 $B_g$ 单极，$v$ 为单位，故 $A=(v-z^3)/h(z)$ 为单位，$B$ 单极。于是 $R_g=h_*$，由 $e_g=1$ 得 $h_*=1$。
