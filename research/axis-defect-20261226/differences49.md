# 逐行相减后只剩一个秩一修正

## G2107a　去掉常数二

从 G2106b 的各式去掉 $2\sum_u z_u$。用 $v=h-t$，其余的分子是 $t(t-h)$ 或 $t(t+h)$。每行除以 $t$，得
$$
    \sum_{u=1}^{p-1} M_{ru}\frac{z_u}{pu}=0,\qquad
    M_{ru}=\begin{cases}
       (t-h)/(t-pu),&u\le r,\\
       (t+h)/(t+h-pu),&u>r ,
    \end{cases}
       \quad t=c+pr .                                         \tag{2107}
$$
矩阵有 $p$ 行、$p-1$ 列。这里先在特征零除去 $pu$，以下对矩阵本身作模运算。

## G2107b　满列秩

所有分母都与 $p$ 互素。在 $\mathbb Z_{(p)}$ 中模 $p^3$ 展开，
$$
    M_{ru}\equiv 1+\frac{pu}{c}
       +p^2\left(\frac{u^2-ru}{c^2}
                        -\frac{\mathbf1_{u\le r}}c\right).
$$
在上支写为 $1+(pu-h)/(t-pu)$，在下支写为 $1+pu/(t+h-pu)$ 即得。对 $1\le r<p$ 取相邻两行之差，除以 $p^2$ 再模 $p$，得到方阵
$$
              -\frac{1}{c^2}\big(u+c\mathbf1_{u=r}\big)_{r,u}.
$$
其核中向量所有坐标相同，因为每行都有相同一项 $\sum u X_u$。而 $\sum_{u=1}^{p-1}u\equiv0\bmod p$，故该共同坐标为零。由此差分方阵在有理数上可逆，原矩阵在复数上满列秩。与 $z_u\ne0$ 冲突。

这就证明 (2099)。结论只判断允许参数集合的有限性。没有排除孤立参数，也未把一般二维反例归入这样的次数。
