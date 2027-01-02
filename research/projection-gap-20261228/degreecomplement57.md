# 分母一个极点时保留正列的余因子

## G3171a　两个次数的精确联结

在 G3170b 仍有 $K\ge2,\ c=Ke,\ l=c-a,\ 1\le l\le e$。写 $P=P_0 P_1$。G3167a 关于斜率分子的论证给 $U=c_0 P_0^e$，且 $d_0=e\deg P_0$。唯一有限极点因子的次数为 $d_0>0$，因此由 G3163a，
$$
     k\mid D,\qquad U-\lambda V=c_1 Q_1^{D/k},\qquad
          Q_1\mid Q,\qquad (D/k)\deg Q_1=e\deg P_0 .         \tag{3171}
$$
$A$ 至少有两个不同根，而总次数为 $k+1$，故 $K\le k$。又 (3164) 现在化为
$$
            Q^D\Psi=C P_0^{(K-1)e} .
$$
由 G3169a 可知 $P_1$ 不可能为常数。用 (3164a) 记 $b_1=\deg P_1$，得
$$
        -\deg\gamma=eDM+(K-1)e b_1+w_+ .
$$

## G3171b　两个因子必须满重

由 G3164b 的雅可比上界，得到
$$
         2(K-1)e b_1 < (D+Ke+Dl-2eD)M .                     \tag{3171a}
$$
若 $l\le e-1$，右侧至多为 $e(K-D)M\le0$。故 $l=e$，此时右侧为 $(D(1-e)+Ke)M\le KM$。由 $K\ge2$ 得 $b_1<M$。

另一方面 (3171) 给 $ke(DM-b_1)/D\le\deg Q=cM$，即
$$
                       b_1\ge D(k-K)M/k .
$$
若 $k>K$，因 $D\ge k$，与 $b_1<M$ 矛盾。故 $K=k,\ l=e$。这里没有将 $Q_1$ 默认为整个 $Q$。
