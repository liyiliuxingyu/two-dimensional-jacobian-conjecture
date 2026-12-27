# 单一近支的仿射情形

## G2181a　恢复两图记号

在本节及以下各节采用 [G317](../contact-20261220/cover20.md) 的另一组符号
$$
       N=d(n+1)+2,\quad m=N-d=dn+2,\quad
       H=R(L)+L^N w,\quad \Phi(T)=T^N R(1/T),
$$
$R(0)=\alpha\ne0,\ \deg R<N$。第一图的两个目标 $X,Y$ 对 $w$ 的次数为 $p,q$，满足
$$
   \deg_w X_i\le p-ri,\quad \deg_w Y_i\le q-ri,\quad
              X_LY_w-X_wY_L=\epsilon H^n,\qquad
                     \epsilon\ne0,\quad r\ge1 ,
$$
其中 $X_i,Y_i$ 为 $L^i$ 系数。另需 G317 的全部首式条件，特别 $p,q$ 互素。第二图 $L=1/T,\ w=T^m Z-\Phi(T)$ 上 $X,Y$ 仍为多项式，临界线为 $Z=0$。以下均在这个两图模型内，不把一般反例预设为此模型。

把临界像的正规化参数记为 $t$，已知解为 $(t,0)$。按 [G325](../contact-20261220/ends20.md) 删去该厚解。若某一普通分量只有一条近支且无远支，则由 [G2068](../axis-defect-20261226/oneend49.md)，$T$ 是参数 $t$ 的有理函数，有限极点总阶 $A$ 是零或一，且
$$
               w=-\Phi(t),\qquad T\sim t/\rho,\qquad
        J_{N,n}(\rho)=I_{N,n},\quad \rho\ne1 .
$$

## G2181b　秩一固定点排除

当 $A=0$ 时 $t=\rho T+b,\ b\ne0$。于是 $T(t)$ 有唯一有限固定点 $t_0=b/(1-\rho)\ne0$，此处 $Z=0$，落到同一参数的临界点。若映射微分秩一，由 [G2072a](../axis-defect-20261226/rankone49.md)，临界像参数支重数 $s\ge2$，且 $\lambda=T'(t_0)$ 满足
$$
                       J_{s,n}(\lambda)=I_{s,n}.
$$
局部同一参数的重标记不改变固定点乘子。若像支光滑，则秩一模型在同一参数处只有厚轴，没有这样的普通解。由于 $\lambda=1/\rho$，G2177–2180 给出矛盾。因此仿射情形的该点只能有秩零。本论证没有排除带有限极点的二次有理函数。
