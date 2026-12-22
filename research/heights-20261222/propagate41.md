# 把强迫下标传到后继节点

## G1423a　固定一套有限系数

回到任意矩形 Keller 对，沿用 G1368。令 $b=pB,\ S=p+q$，取
$$
   \Lambda=\{\lambda=p+j/B:j>1-b,\ v_j\ne0\},\qquad
              c_\lambda=v_j,\quad \max\Lambda=S .
$$
对实数 $\alpha\ge1/B$ 定义
$$
       T_\alpha=P Q-\sum_{\lambda\in\Lambda,\ \lambda>\alpha}
                              c_\lambda P^{\lambda/p} .       \tag{1423}
$$
所有分数幂从 $P^{1/b}$ 取整数次幂，由同一次开根延拓，不作互相独立的选择。$T_\alpha$ 不一定是多项式，但和式有限。恒有
$$
                  dP\wedge dT_\alpha=K P\,dX\wedge dY .
$$
$K$ 为雅可比常数，不是斜率的分子。后文保留 $X$ 作移动坐标，置 $Y=1/t$，用 $t$ 的负次数表示极阶。

## G1423b　起点

在 $\rho=0$，即固定 $X$ 时，由 (1368) 有
$$
                  T_{1/B}=-\frac Kb G(X)t^{-1}+O(1).
$$
取 $X=c$ 为任一高重根，$[Y^b]P$ 在此重数为 $pA_c$，$A_c>B$。按 G245a，$G$ 在此为单零。起点的公共极阶是 $E=B$，选定根在公共底中的重数为 $m=A_c$。故
$$
              \alpha=(1-\rho)/E=1/B,\qquad m\alpha>1 .
$$
以下沿这条根逐步加大 $\rho$。这一起点允许首系数有多个不同根。
