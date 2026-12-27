# 两个根的重数均可任意指定

## G2792a　统一的普通伴随定理

取 G2757 的柱面模型，设 $R$ 只有两个不同根。以一次变量变换将所考察的根化为零，另一根化为一。允许调整非零常数。具体地，在 (2781) 取 $\lambda=(S-\alpha)/(\beta-\alpha)$，$s^q=\lambda$，原来的 $t$ 除以 $(\beta-\alpha)^{1/q}$。开根方程中的常数也可由 $X$ 的常数倍吸收。因此写成
$$
 \begin{gathered}
        R=z^l(z-1)^k,\qquad m=pl,\quad h=pk,\quad
                  M=m+h,\quad \tau=p/q,\\
        D=qM-m-1,\qquad \delta=(q-1)m-1,\qquad D=qh+\delta .
 \end{gathered}
$$
其中 $l,k,a,p\ge1,\ q\ge2,\ \gcd(p,q)=1$。下面证明沿零根轴像只有一条普通伴随分量，次数为 $aD$。交换 $l,k$ 即同时得到另一条轴像的结论。还将计算正规化亏格、有限分歧值和两像的全部相交位置。$p=k=1$ 时包含 G2782 的情形。

## G2792b　坐标表

以 $s$ 为零根轴像的正规化参数，$x=t/s$ 为比值，$\lambda=s^q$。在一般点上
$$
               z=\lambda(1-x^q),\qquad
                      X^a=Y=\frac{z^l(z-1)^k}{xs} .           \tag{2792}
$$
先在 $x,\lambda$ 平面建立余下的方程，判定不可约性，再分别开 $s,X$ 的根。不预设总覆盖传递会使每个固定分歧值的普通部分也传递。
