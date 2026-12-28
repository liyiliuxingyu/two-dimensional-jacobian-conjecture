# 全部远方向保留同一首次非整幂

## G2186a　不必预设远支首项为一

在临界像的任一远支取
$$
            W=w/w_*,\qquad k=L/w^r,\qquad
                W(0)=c\ne0,\quad k(0)=\kappa\ne0 .
$$
按 G2056 的记号令 $\widehat A(z,k)=z^pX(kz^{-r},1/z)$，$\widehat B$ 类同。取 $P_\eta(s)=\eta^p P(s/\eta)$，$Q_\eta$ 类同，考虑方程组
$$
  \begin{aligned}
   W^p\widehat A(\eta/W,k)&=P_\eta(s),\\
   W^q\widehat B(\eta/W,k)&=Q_\eta(s).
  \end{aligned}
$$
实际的 $(W,k,s)$ 满足两式至 $O(\xi^\beta)$。在 $(0,c,\kappa,1)$，左侧对 $(W,k)$ 的行列式由 G317b 非零，故有唯一形式解
$$
           W=f(\eta,s),\qquad k=g(\eta,s)
$$
展开在 $(0,1)$。代入实际的 $s$ 后误差仍为 $O(\xi^\beta)$，因为线性部可逆。令 $\eta=0$，由齐次首式和 G325b 精确得到
$$
                   f(0,s)=c s,\qquad g(0,s)=\kappa .
$$

## G2186b　与首系数无关的同一阶

将 $s$ 中所有 $\xi^{N j}$ 项记为 $s_0(\eta)$，由 G2185 有
$$
       W=f(\eta,s_0(\eta))+c[\xi^h]s\cdot\xi^h+O(\xi^{h+1}).
$$
故在每个远方向，$w/w_*$ 首个指数不被 $N$ 整除的项都恰好出现在 $h$，且系数非零。选取 $\xi$ 的根只改变系数的表示。因此在每条远支上
$$
      w\ne-\Phi(t)\text{ 作为函数},\qquad
          \operatorname{ord}_{1/t}(w+\Phi(t))\le h-N .          \tag{2186}
$$
若 $c\ne1$，左侧更是 $-N$。特别由 G349c，
**临界像的一条普通分量上 $w=-\Phi(t)$ 恒成立，当且仅当它没有远支。**
本节只用本原性、雅可比条件和局部展开，不依赖原函数在有限处的极阶。
