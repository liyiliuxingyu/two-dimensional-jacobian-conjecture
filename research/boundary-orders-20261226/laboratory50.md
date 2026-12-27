# 可消元的有理局部模型

## G2172a　外积和一次分裂

为比较两种算法，取 $b\ge2$，$D,m,n\ge1$，$(m,n)=1$，$n\mid D$。置
$$
 \begin{gathered}
     d=(b-1)D,\quad K=m+(b-1)n,\quad
       N_0=bDK,\qquad Z=Y^d z,\quad L=z/Y^D,\\
       \mathcal T=L^m(z^b-1)^n,\qquad
                    W=(z^b-1)L^{1-b}.
 \end{gathered}                                                 \tag{2172}
$$
由 $d\log\mathcal T=m\,d\log L+n\,d\log(z^b-1)$ 有
$$
      d\log\mathcal T\wedge dW
         =-bDK Y^{d-1}dY\wedge dz=-N_0\,dY/Y\wedge dZ .
$$
可在 $\mathcal T$ 大时取 $U=\mathcal T^g,\ V=W/U$。这是局部有理式，有分母，既非原平面的多项式 Keller 对，也不假定它能延拓为那样的映射。

由 $\mathcal T=Y^{-N_0} Z^m(Z^b-Y^{bd})^n$，在 $d$ 处分裂。中心 $z=0$ 有重 $m$、末宽度 $bD$、高度 $W=-L^{1-b}$，其中 $L^m=(-1)^n\mathcal T$。其他 $b$ 个中心是 $b$ 次单位根，每个重 $n$，末宽度 $d+Dm/n$，高度为零。所有量也可直接在 $Y=0$ 的各末图取极限核实。分裂点的 $\Phi=Dm$，$D(v)=(b-1)/m$。

## G2172b　一个确实可取满的模型

高度零被全部非零中心占满，因为 $bn(d+Dm/n)=N_0$。离开方向只有中心零这一叶，$p_0=b-1$，恰满足 G2156b。即使 $b=2$ 也有三个子方向。它说明二叉排除不能只靠局部外积直接扩大到所有分裂。这个模型在 $\mathcal T$ 大的各个末线附近用于检验局部次数，不用于检验原映射的整体正规性。
