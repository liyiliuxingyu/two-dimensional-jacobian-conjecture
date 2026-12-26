# 负方向不能过早返回

## G1951a　禁用一个小区间

设 $p\ge79,\ q<8p$，记 $g=M-h=q(q-p)$，$N=\lfloor s_*/3\rfloor$。要证明不存在
$$
             1\le b\le N,\qquad 0<y=M-e_b\le g/8 .           \tag{1951}
$$
若存在，取最小的 $b$，令 $bE+y=tM$。有 $\gcd(t,b)=1$，否则可将 $b,t,y$ 同除以一个公因子，仍满足 (1951)。

若 $\gcd(b,h)=1$，则 $b,2b$ 都不超过 $s_*$ 且均与 $h$ 互素，$e_b=M-y,\ e_{2b}=M-2y$ 都至少为 $h$。若 G1950a 第一条不成立，二者均被 $p$ 整除，故 $p\mid M$，矛盾。

## G1951b　分母本身被小素数整除时

所以 $p$ 或 $q$ 整除 $b$，特别 $b\ge p$。若 $p\mid b$，则 $p\nmid y$ 由 $\gcd(t,b)=1$。若 $q\mid b$，则 $q\mid y$，又 $0<y\le g/8<h$，故仍有 $p\nmid y$。

取 $1\le n<b$ 使 $tn\equiv-1\pmod b$。对 $j=0,1,2$，
$$
         e_{n+jb}=M-(Y+jy),\qquad Y=(M+ny)/b .
$$
事实上代入 $E=(tM-y)/b$ 即得同余，$Y$ 是整数，并且
$$
      0<Y+2y<M/p+3y\le M/p+3g/8<g
$$
由 $M/(pg)=1/p+1/(q-p)<5/8$。
