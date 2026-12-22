# 两个底值时的 Laurent 坐标

## G984a　无穷图有两个原像

接下来取 G905 的 $u=M=q=2$。仿射变换使 $F=t^2-1$，按 (892a) 记
$$
        m=c-2\ge2,\quad k=2m+3,\quad p=2m-1,\quad B=k+1 .
$$
取一次以下多项式 $H$ 满足 $H(\pm1)=\beta_\pm$。置
$$
  \lambda^2=F,\qquad x=(z-H)/\lambda,\qquad r=(t+1)/\lambda ,
      \qquad t=\frac{r^2+1}{r^2-1},\quad\lambda=\frac{2r}{r^2-1}.
$$
此处 $r$ 是新变量，(889a) 的整数已经固定为零。$\lambda$ 换号给 $(x,r)\mapsto(-x,-r)$，两个目标都不变。$r=\pm1$ 时 $z/t$ 有界，故两式均在 $\mathbb C[x,r,r^{-1}]$。事实上 $r$ 从零趋向无穷时可能的分母只有 $r,r\pm1$，后两者已由 (905a) 和第二目标同样的估计消去。

## G984b　两个极点的首式

写 $r_+=r,\ r_-=1/r$。在 $r_i=\infty$，$x$ 就是终点参数的非零常数倍，因为 $H(t)-\beta_i$ 有至少一阶而 $\delta=1/2$。因此
$$
 \begin{aligned}
    U&=P_+r^2+B_+r+C+B_-r^{-1}+P_-r^{-2},\\
    V&=R_i r_i^p+O(r_i^{p-1}),\qquad
      \deg P_i=2k,\quad\deg R_i=pk .
 \end{aligned}                                                 \tag{984}
$$
$P_i,C$ 都是偶多项式，$B_i,R_i$ 都是奇多项式。用 (976) 以前的行列式直接换元，得到同一非零常数 $\kappa_*$ 使
$$
       J_{x,r_i}(U,V)=\kappa_* r_i^{2m}(1-r_i^{-2})^{2m+1}.
                                                               \tag{984a}
$$
反向取倒数时，导数的负号与奇次幂的负号抵消。
