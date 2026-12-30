# 用显式线性泛函检查奇次余式

## G4348a　保留最左边的列

对 [G4248](../axis-contact-20261230/fork70.md) 的 $V=YX^2+Y^r$ 取 $s=r-1\ge2$。在奇次输出权 $2N+s$ 中取基 $B_j=X^{2j+1}Y^{N-sj}$，$0\le j\le J=\lfloor N/s\rfloor$。第 $j$ 列为
$$
                 2(N-rj) B_j-2rj B_{j-1}.
$$
若 $r\nmid N$，所有对角元非零。若 $N=rk$，$k\le J$，去掉第 $k$ 行和第 $k$ 列后行列式非零，空矩阵也按一处理。置
$$
               \Lambda(B_j)=
                \begin{cases}
                       0 & j<k,\\
                       (-1)^{j-k}\binom jk & j\ge k .
                \end{cases}
$$

## G4348b　核和边界

对 $j>k$，$(k-j)\Lambda(B_j)=j\Lambda(B_{j-1})$，所以 $\Lambda$ 消去每列。$j=k$ 时只需注意前一项为零，$k=0$ 时该列就是零。因 $\Lambda(B_k)=1$，结合子式得到像恰为 $\ker\Lambda$。这与 [G4250](../axis-contact-20261230/oddfork70.md) 的结论一致。

若 $N=0$，唯一输出单项式为 $X$，其系数必须为零，而非自由。一般情形则得到明确的组合条件
$$
        \sum_{j=k}^J(-1)^{j-k}\binom jk [B_j]\,G=0.
$$
这里只约束输出 $G$ 的这一奇次权，还要另查偶次部分。
