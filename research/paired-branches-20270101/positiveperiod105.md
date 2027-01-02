# 正极组的取整周期

## G7042a　固定中心后的最后一项

在 $E_O>0$ 处仍写 $r,d,s$，则 $\rho=1+SE$。有
$$
        s\mid Sd-1,\qquad s\mid u\ \text{或}\ s\mid v,\qquad
                rE=\frac{z}{s},\quad z>0,\quad (s,z)=1 .
$$
直接核对如下。固定中心后，两目标首式 $P,Q$ 次数 $ud,vd$，在 $w$ 上极阶 $uE,vE$。各自的纵次支撑模 $s$ 只有一类。由 [G6919](../simple-directions-20270101/verticalends103.md)，$uPQ'-vP'Q$ 是非零常数，所以在零处一个不消失，另一个有一次项。故 $s>1$ 时两类分别为零和一。特别 $s\mid Sd-1$，$(s,d)=1$，由此 $s\mid u$ 或 $s\mid v$。

再由最高项的两个系数均在中心域，$ru(E-d\rho)$、$rv(E-d\rho)$ 是整数，故 $rE\equiv d r\rho\bmod1$。因 $(s,d)=1$，分母恰为 $s$。这还包括 $s=1$ 的情形。

## G7042b　小数部分只留一个周期尾

写 $kd=s t+j$，$0\le j<s$。有
$$
       T_O(k)=t+j-2\sum_{h=1}^j\{h S z/s\}.
$$
因为 $r\rho=r+SrE$，且 $\gcd(S z,s)=1$。故 $T_O(k+s)=T_O(k)+d$。本式允许 $s>1$ 且 $j=0$，此时和为空。不能把 $T_O(k)$ 在一般 $k$ 上都换成 $kd/s$。
