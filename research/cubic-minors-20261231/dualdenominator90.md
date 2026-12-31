# 从系数配对到方程导数

## G5809a　直接给出一组对偶基

沿 G5808，记 $D(Z)=\sum_{j=0}^m d_j Z^j$，$d_m=1$。置
$$
          b_i=\sum_{j=i+1}^m d_j w^{j-1-i},\qquad 0\le i<m .
$$
对 $0\le k<m$，有 $\lambda(w^k b_i)=[k=i]$。$k\le i$ 看次数即得。$k>i$ 时用 $D(w)=0$，原式中取系数的元素等于 $-\sum_{j=0}^i d_j w^{j-1-i+k}$，其次数至多 $k-1$。这也直接验证 G5808 的对偶性。

## G5809b　取乘法矩阵的对角和

对 $v\in K$，将 $\lambda$ 延拓到分式域上的线性泛函。有
$$
 \operatorname{Tr}(v)=\sum_{i=0}^{m-1}\lambda(vw^i b_i)
          =\lambda(vD'(w)).
$$
最后一步逐项数 $d_j w^{j-1}$ 出现的 $j$ 次。因此 $A[w]^\vee=D'(w)^{-1}A[w]$。特别地
$$
          R^\vee=\Phi_X^{-1}R,\qquad
          B^\vee=(T')^{-1}B .
$$
前式代入 $X=x(u)$，后式取 $D(Z)=(T(Z)-T)/\operatorname{lc}(T)$，非零常数不改变格。本证明没有用各个共轭根的插值求和，也不要求在每个底值处方程有不同根。
