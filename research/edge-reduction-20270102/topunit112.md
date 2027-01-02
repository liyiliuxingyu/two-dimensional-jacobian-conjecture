# 最高项阻止一个归一差出现极部

## G7576a　对非零多项式的算子

定义 $\mathcal L(B)=A B'-v A' B$，也在剩余域中使用约化的算子。若 $B\in K[p]$ 非零且 $j=\deg B<em$，则
$$
          [p^{eu+j-1}]\overline{\mathcal L}(B)
                      =(j-em)\operatorname{lc}(B) .
$$
在 $\ell>em$ 时此项不为零。所以次数小于 $em$ 的多项式上约化算子单射。即使 $j=0$，$B'$ 部分为零，公式依然成立。

## G7576b　形式核验的索引

为免对常数求导时出现负下标，可先乘以 $p$。令 $E(B)=p B'$，则 $[p^j]E(B)=j[p^j]B$，且 $\deg E(B)\le\deg B$。于是 $A E(B)-v E(A)B$ 在 $eu+j$ 次给上节相同的系数。EdgeEuler.lean 中 $\mathrm{top}$ 和 $\mathrm{noKernel}$ 在域上证明这一项和无核结论，明确要求两个整数在域中的像不同。

若只知特征不整除 $v$，并不足以排除 $j-em$ 在该特征消失。[G7570](rightdegree112.md) 给出的素数范围保证所有这些差同时非零。
