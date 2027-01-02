# 每条下边在除去步长后均无重根

## G4465a　第一族的最低系数

对 G4459 的第 $i$ 条边，在 $k=K_i+lP_i$ 处，$k$ 的第 $i$ 位等于 $l$，而 $n-2k$ 的第 $i$ 位等于 $n_i-2l$，其余各位都不随 $l$ 改变。用 [G4437](../coordinate-support-20261230/reduced72.md) 的阶乘单位公式得
$$
 \frac{\operatorname{ac}(r_{K_i+lP_i})}{\operatorname{ac}(r_{K_i})}
       =\frac{n_i!}{(n_i-2l)!\,l!}
                  \left(\frac{(-1)^{D_i}}{4u}\right)^l\bmod\pi .
$$
符号来自两点的阶差 $lD_i$，且局部单位的 $P_i$ 次幂模 $\pi$ 不变。故按 $Z$ 升幂排列的 $\widehat P_u$ 是下列多项式经非零缩放、取倒数多项式再乘非零标量所得，
$$
                  E_j(W)=\sum_{l=0}^{\lfloor j/2\rfloor}
                       \frac{j!}{(j-2l)!\,l!}W^l,\qquad j=n_i .
$$

## G4465b　奇数位同样成立

有 $E_0=E_1=1$，且
$$
 E_j=E_{j-1}+2(j-1)W E_{j-2},\qquad
            2W E'_j=j(E_j-E_{j-1}) .
$$
两式都由逐项比较得到。$2\le j<\pi$ 时相邻两项无共同根，因常数项均为一，可由第一式向下递推。由第二式 $E_j$ 无重根。这个论证同时包括 $j$ 奇数和偶数。

对 G4462 的边，G4463 给出的分母等于边长，$\widehat P_u$ 一次。故所有斜率的 $\widehat P_u$ 均无重根。
