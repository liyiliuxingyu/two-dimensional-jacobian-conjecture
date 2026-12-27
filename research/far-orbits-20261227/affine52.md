# 把同一仿射式的全部普通解合在一起

## G2317a　两图假设与题目

沿用 [G317](../contact-20261220/cover20.md) 的全部条件，交换目标使
$$
 \begin{gathered}
  N=d(n+1)+2,\quad m=dn+2,\quad i+j=n+1,\quad h=mr+1,\\
  a=mi,\quad b=mj-1,\quad p=ih,\quad q=jh-r,\quad
         K=a+b=Nn+1,\quad M=aq=bp+i .
 \end{gathered}
$$
在曲面 $\mathcal S$ 上，$F=(X,Y)$ 有限，第一图雅可比为 $\epsilon H^n$，其中
$H=R(L)+L^N w,\ \epsilon=i,\ R(0)=\alpha\ne0$。第二图用
$L=1/T,\ w=T^m Z-\Phi(T)$，雅可比为 $-\epsilon Z^n$。写
$$
  \mathcal A=\{L=0\},\quad\mathcal V=\{T=0\},\quad
  \mathcal D=\{Z=0\},\quad \Gamma(t)=F(0,t)=(P(t),Q(t)).
$$
$\Gamma$ 是 $\mathcal E$ 的正规化，处处浸入，后一点因沿 $\mathcal A$ 雅可比非零。

## G2317b　选定一条参数关系

把 $F=\Gamma(t)$ 的已知解 $\mathcal A$ 删去。由 [G2207](../boundary-orders-20261226/both50.md)，每条剩余分量都有远支，且 $w=t$ 不能恒成立。固定
$$
        \lambda(t)=ct+b_0,\quad c\ne0,\quad \lambda\ne{\rm id},
              \qquad s(w)=(w-b_0)/c .
$$
令 $C$ 是所有满足 $w=\lambda(t)$ 的普通分量之并，以下讨论 $C$ 非空时的必要条件。近支上 $w-t\to0$，故 $C$ 全由纯远分量组成。反之每条纯远且所有 $w/t$ 首值相同的不可约分量都属于某个这样的并，因 $w-ct$ 在完备正规化上无极点，见 [G2210b](../boundary-orders-20261226/degrees50.md)。同一首值下常数项可以不同。
