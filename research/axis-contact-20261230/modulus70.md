# 一个不需要根值近似的模长界

## G4236a　将两条副对角线配成共轭

设 $F_r(z)=0$，$r\ge1$。取 $\lambda^2=z$，置 $v_j=F_j(z)/\lambda^j$，有 $\lambda\ne0,\ \operatorname{Im}\lambda\ne0$，并且 $v_{-1}=v_r=0,\ v_0=1$。由 G4235，
$$
  \big((j+A)\lambda+(j+B)\lambda^{-1}\big)v_j
             =(j+1)v_{j+1}+(j+A+B-1)v_{j-1}.
$$
取 $w_0=1,\ w_{j+1}=w_j(j+1)/(j+A+B)>0$。各行乘 $w_j\overline v_j$，求和 $0\le j<r$。右边相邻两行的交叉项互为共轭，所以总和为实数。

## G4236b　细分等号

左边取虚部并除以 $\operatorname{Im}\lambda$，注意 $|\lambda|^2=|z|$，得到
$$
     |z|=\frac{\sum_{j=0}^{r-1} w_j(j+B)|v_j|^2}
                  {\sum_{j=0}^{r-1} w_j(j+A)|v_j|^2}.
$$
由于 $B-A=1/2-1/\nu\ge0$，这是 $(j+B)/(j+A)$ 的加权平均，给出
$$
            \frac{r-1+B}{r-1+A}\le |1+c^2|\le B/A .
$$
$\nu=2$ 时恰为一，$\nu>2$ 时严格大于一。若 $\nu>2,\ r>1$，两个界均取不到等号，因为 $v_0$ 与 $v_{r-1}$ 都非零。末项若为零，三项递推倒推会使 $v_0=0$。
