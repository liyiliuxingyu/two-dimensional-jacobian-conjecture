# 齐次方程允许的第二层自由项

## G7558a　用高次截断保持次数界

沿用 [G7557](nextorders111.md)，记 $H=[\Theta]_{\ge3}$，截断是按 $p$ 的指数进行，$\Theta-H$ 的指数至多二。对线性算子
$$
             \mathcal D(S)=(r/L)S'D-SD'
$$
有 $\mathcal D(H)=-\mathcal D(\Theta-H)$，故其次数至多 $3r+1$。这里左侧是多项式，右侧虽用 Laurent 级数计算，次数上界对两边同样成立。

若 $T$ 次数大于二，已知其次数恰为 $3L$。取 $\rho$ 使 $T/C-\rho H$ 消去这个首项。由于 $\mathcal D(T/C)=p\widehat V$，相减后仍有相同的像次数上界。

## G7558b　保留两项常数

若所得多项式还含高于二次的项，再用 [G7557](nextorders111.md) 的最高系数计算，次数又须为 $3L$，矛盾。原来无高次项时直接取 $\rho=0$。因 $H$ 至少有三次因子，$p^2\mid T$ 给出
$$
              S=T/C=\lambda p^2+\rho[h^L]_{\ge3}.
$$
此式仅给必要形式。尚未利用 $\widehat N$ 的全部次数限制，也没有假定每一对 $\lambda,\rho$ 都能延拓。后面只从 $\widehat V$ 与第三张图取必要条件。
