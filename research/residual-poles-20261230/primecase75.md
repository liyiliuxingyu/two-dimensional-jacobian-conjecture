# 七次时星点轨道的大小

## G4642a　先排除只有一根匹配

设 $n=7$。若 $t=1,\ \alpha>0$，由 [G4309](../quartic-support-20261230/onematch71.md) 得到坐标，违反 [G4298](../quartic-support-20261230/baseflip71.md)。若 $t=1,\ \alpha=-a/h<0$，则 $h<7,\ 1\le a<h,\ \gcd(a,h)=1$，且
$$
                  h-a\ge2+7-h,\qquad \deg_x f(x,0)=0 .
$$
只能 $h=5,6$ 且 $a=1$。因星点轨道已有一根匹配，$d=h$。其余根由 G4640 同指数，故 $L\lambda=1$。正首指数之和为一，根的初等对称式给 $\deg_x f\le1$。若为零，$f$ 仅依赖 $b$，违反既约性。若为一，已由 [G4298](../quartic-support-20261230/baseflip71.md) 排除。

## G4642b　第二匹配根也在星点

设 $t\ge2$。全部匹配根的接触阶严格小于 $\alpha$，其余根至少为 $\alpha$。由 [G4308](../quartic-support-20261230/nearest71.md)，星点含前两根，故 $2h\le d\le7$，$h$ 为二或三。两者都不整除七，故 $d<7$，也不可能 $\lambda=\alpha$。由 G4641 只余
$$
                (h,t,d,L)=(2,2,4,3),\ (2,3,6,1),\ (3,2,6,1).
$$
下面只按这三组分拆。
