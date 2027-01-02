# 对有界支使用恰好一半的行

## G5561a　核对估计范围

记补轴后的同尺度首根多重集为 $J_*$，所取有界支极限的集合为 $I$。取 $1\le k\le m$。$w^k X$ 在两张图均正则，见 [G5277](../branch-moments-20261231/moretraces83.md)。在同尺度部分提取 $T^{z+k}$ 后可作 G5560 的整簇求和。依 [G5290](../branch-moments-20261231/evenerror83.md) 和 [G5291](../branch-moments-20261231/errortrace83.md)，令 $\eta=0$ 的误差次数和偶部次数上界分别是
$$
         4(z+k)-20z-5<-4m-1,\qquad
         4(z+k)-24z-6<-4(m+z)-2 .
$$
两式由 $k+m\le j\le4z$ 即得。有界支的误差次数至多 $3-16s$。因 $\mu>2s$，在有界支上除 $T^s$ 外没有正次项。故 G5559 适用。

## G5561b　给出权重

令 $E_0=(h^2-R_0^2 A^3)/w^2$，它有 $j$ 个互异非零根。由 [G5292](../branch-moments-20261231/boundedset83.md) 在有界支上求首项，再用 G5559 得
$$
     0=\sum_{\alpha\in I}\frac{\alpha^k A(\alpha)}{h(\alpha)}
            =-\sum_{\alpha\in I}\frac{\alpha^{k-1}}{E_0'(\alpha)}
                         \qquad(1\le k\le m).
$$
由插值，在全部根上求和为零，所以补集也满足各式。若两组均非空，在根数较少的一组取与根数相同的前几行，得到可逆矩阵乘非零权重向量为零。故 $I$ 只能为空或全体。
