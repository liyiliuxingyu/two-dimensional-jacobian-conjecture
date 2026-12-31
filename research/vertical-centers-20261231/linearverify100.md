# 检查缩放方程的唯一性及非齐次项

## G6682a　把齐次解的争议化为系数比较

[ScalingLaw.lean](ScalingLaw.lean) 在特征零域上，对 $0<m<n$ 证明
$$
            n X f'=(nk+m)f
                 \quad\Longrightarrow\quad f=0,\quad
                              f\in K[X],\quad k\in\mathbb N .
$$
比较任一指数 $j$，$nj=nk+m$ 在整数中无解。再证同一非齐次方程的两个解相等。这里 $k$ 正好允许先对 Laurent 多项式乘 $X^k$。在 G6679、G6680 的首一反演中，$\tau$ 只以整数次幂参与，除去最高项后只需加、乘以及除以非零常数，故这个唯一性检验适用。另验 G6676 的两个间隔估计。六条定理见[记录](scalinglawlean.log)。

## G6682b　有理测试对

在 [shear100.py](shear100.py) 中取 $1\le k<m$，
$$
 \begin{aligned}
     P&=z^{m+k}(z-1)^{m-k}(\widehat v+u/z)^m,\\
     P Q&=z(z-1)(\widehat v+u/z)/k .
 \end{aligned}
$$
对 $\widehat v,z$ 求行列式恰为一，可先将 $\widehat v+u/z$ 视作独立变量。$Q$ 一般有分母。脚本直接以 $[z^{-1}]\partial_z(PQ)P^{-1/N}$ 取 $[Y]\,(PQ)$，与 G6680 的截断式比较，含缩放 $\tau$ 和低阶修正 $u/z$。共 672 次有理数计算，见[输出](shear.log)。该对不能作为多项式反例。
