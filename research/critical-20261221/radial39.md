# 一个不要求光滑模型的双向检查

## G1250a　沿射线积分

由 G1246 还可把 $W$ 换成
$$
                       J=W-YX+SR .
$$
在底面有限处 $J$ 仍整。沿一般径向直线 $Y=z,S=\lambda z$ 这是 $W-z\,dW/dz$，所以在无穷处相对于 $z$ 的极阶严格小于一。要核对整性，在坐标轴的一般点用 G1242a。在其余可能的极点处固定一般 $Y$，取 $t=S-\lambda Y$ 为横截参数。按 $t$ 的 Puiseux 展开，$W$ 只有非负次幂。算子 $Y\partial_Y+S\partial_S$ 正是新坐标中 $Y\partial_Y+t\partial_t$，不会使它出现负次幂。这里的系数在 $\mathbb C(Y)$ 的代数扩张中求导，故适用于除子一般点。由 G1246 即得整性。

## G1250b　另一个本原元

由微分 $dJ=-Y\,dX+S\,dR$ 可知，若 $X,R$ 代数独立，则 $J$ 是 $\mathbb C(Z)$ 对 $\mathbb C(X,R)$ 的本原元。这不意味着换底后 $J$ 仍整。作为 $\mathbb C(Y,S)$ 上的元素，它即使不本原，仍有
$$
    \prod_{\tau}(w-\tau J)=w^n+\sum_{k=1}^n A_k(Y,S)w^{n-k},
                   \qquad \deg A_k<k .                       \tag{1250}
$$
积遍历固定高度的所有域嵌入，$n=n_Z$。证明同 G1246b。特别 $\operatorname{Tr}(J)$ 是常数。若 $J$ 本身为常数，则沿一般直线有 $W=J+z\,c(\lambda)$。在函数域内这使 $W-J$ 除以 $Y$ 后代数依赖于 $S/Y$，由 G1247b 的末段矛盾。故 $J$ 非常数。
