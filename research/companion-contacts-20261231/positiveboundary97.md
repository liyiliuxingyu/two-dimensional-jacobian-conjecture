# 不先假定边界是可逆除子

## G6390a　只在光滑曲面上作数值计算

定义有效有理除子
$$
                      D^*=D+\sum_i d_i E_i .
$$
由 G6389，$D^*\cdot E_i=0$，$D^*\cdot A=1$，支撑为整个边界。任何不在边界的完备曲线都与边界相交。否则它在 $T^o$ 中，两目标正则函数在其上恒定，与 G6382 的拟有限性矛盾。所以每条这样的曲线与 $D^*$ 交数严格为正。

## G6390b　用一个主除子给严格号

取 $U$ 的一般有限值 $\lambda$，令 $C_\lambda$ 为 $T^o$ 中 $U=\lambda$ 的除子在 $Y$ 上的闭包。它非空，因为目标像含稠密开集。由 G6380，有
$$
             \operatorname{div}_Y(U-\lambda)=
                   C_\lambda-pB D+\sum_i a'_i E_i
$$
其中 $a'_i$ 可正可负。与 $D^*$ 相交得到
$$
      0<D^*\cdot C_\lambda
                =pB D^*\cdot D=pB(D^*)^2 .
$$
Hodge 指标定理对 $A$ 和 $D^*$ 又给
$$
               \boxed{\quad 0<(D^*)^2\le 1/r .\quad}
$$
未使用 $D_\infty$ 的 Cartier 倍数存在性。这里 $D^*$ 的平方与严格变换 $D$ 的平方将有不同的符号。
