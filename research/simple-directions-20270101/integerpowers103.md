# 旋转余类把基项变成整数幂

## G6879a　把所有基项分成两行

先看 G6875 的唯一展开。$X,L$ 随 $z$ 乘 $\zeta$ 各乘 $\zeta^{-1}$，$W=z^2T$ 乘 $\zeta^2$。由唯一性，$P$ 各项满足 $2b-i-j\equiv0\bmod e$，$Q$ 各项满足 $2b-i-j\equiv1\bmod e$。把后一式除以 $z$ 得到 $R$ 的展开。于是用 $\delta=0,1$ 分别代表 $P,R$，任一基项除常数外成为
$$
                  w^i s^r T^b,\qquad
          er=2b-i-j-\delta,\qquad 0\le i<e,\ j,b\ge0 .
$$
特别 $r$ 是整数，尚可能为负。展开在 $s$ 可逆的环中有效。

## G6879b　两条同时成立的不等式

按 G6875，$T$ 的最高权为 $c=e(1-\lambda)$，最高单项式为 $w^e s$。上述基项须满足
$$
        i+er\le2b-\delta,\qquad
               i+cb-e\lambda r\le e .
$$
第一条来自 $j\ge0$，第二条来自 $P,R$ 的最高权。两条必须对同一三元组使用。这里 $1<c<2$，且 $\lambda\ge1/2$，并没有把最低例的等号省去。
