# 第一型的导数阶沿每一列固定

## G3234a　两个指数上界

第一型再由 G3230 和 G3232 知 $G(t)=(t-\lambda)^n$，可吸收常数倍，$\lambda\ne0$。由 (3232)，在 $t=0$ 的阶向量是 $(1-n,0)$，在 $t=\lambda$ 是 $(0,1-n)$。令 $N=ub+va-uv>0$，取
$$
               \pi=f^{b-v}g^{-b},\qquad
               \chi=f^{-a}g^{a-u} .
$$
两处都不可能出现 $\pi,\chi$ 的极点，因为它们的极点要求 $f,g$ 同时有正阶。于是
$$
                                 b\le v,\qquad a\le u .
$$

## G3234b　两个坐标都提供整次幂

齐次式为
$$
              P^u U^n+Q^v(U-\lambda V)^n+P^aQ^b V^n=0 ,
$$
每项允许非零常数倍。沿 $P$ 分量 $U-\lambda V$ 消失，另两个一次式为单位，故 $n\nu(U-\lambda V)=a$。当 $a=u$ 时，若另两项首部相消会导致 $\bar Q^b$ 为常数，仍不可能。沿 $Q$ 同理有 $n\nu(U)=b$。由 G3205b，
$$
         \deg S=(n-1)(ap+bq)/n,\qquad
         K=(ap+bq)/n+(n-2)h\ge p+q .
$$
又 $x=ap+bq-up$，且 $up=vq\ge\max(ap,bq)$，所以 $2x\le ap+bq\le nK$。G3233b 排除第一型。
