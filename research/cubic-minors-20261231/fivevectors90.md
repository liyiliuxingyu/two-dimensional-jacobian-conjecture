# 二比一时回到整个自由模

## G5852a　取五个常向量

先设 $P$ 非常数，沿 G5845 以 $s$ 为独立变量，$d=2e$，$e>1$。平移 $S$ 并调整 $Q$ 的常数项，G5844 可写成
$$
               R=a_2 S^2+D(t),\qquad
             a_2\ne0,\quad 1\le v=\deg D<e .
$$
记 $\mathcal V$ 为 $2m$ 个基元的复向量空间，$B=\mathcal V[s]$ 是模的记号。在此基上写
$$
         U^2=A_0+sA_1,\qquad xU^2=B_0+sB_1,
     \qquad E=\langle U,A_0,A_1,B_0,B_1\rangle_{\mathbb C}.
$$
这些分解成立，因为两个乘积的权分别为 $2m-2$ 和 $2m-1$，$U$ 也在 $\mathcal V$ 中。由定义 $\dim E\le5$。

## G5852b　任取消去这些向量的行

令 $L$ 为 $\mathcal V$ 上任一在 $E$ 上消失的线性泛函。对 G5845 的 $K_1$ 使用 G5818 的恒等式，右边前三项在投影后消失，得
$$
    L(K_1)=\frac{H(S')^2}{R}L(\mathcal T),\qquad
      \mathcal T=\frac{(1+\phi xU/S)^2}{1-x/R},
                 \qquad \phi=\frac{SR'}{RS'} .
$$
左边是多项式。以下研究这个等式本身，不预先要求 $L(1)$ 为零或非零。
