# 从判别式估计共轭的相位

## G2376a　先压到单位圆上

沿任一次数 $D$ 趋于无穷且 $h(\alpha)\to0$ 的非零代数数列，取 G2375 的共轭，令
$$
         u_i=\alpha_i/|\alpha_i|,\qquad
                      b_i=|\log|\alpha_i|| .
$$
由正反两个高度，$\sum_i b_i\le2D h(\alpha)$。本原整系数极小多项式的判别式为非零整数，故
$$
      \frac{1}{D^2}\sum_{i\ne j}\log|\alpha_i-\alpha_j|
                               \ge-2h(\alpha) .
$$
对 $0<\rho<1$ 有
$$
  \log|\alpha_i-\alpha_j|
   \le \log|1-\rho u_i\bar u_j|-\tfrac12\log\rho
             +(1+1/(1-\rho))(b_i+b_j).
$$
先提出较大的模，余下距离至多为 $|u_i-u_j|+b_i+b_j$。再用
$|1-\rho u_i\bar u_j|^2=(1-\rho)^2+\rho|u_i-u_j|^2$ 与 $\log(1+x)\le x$。

## G2376b　每个固定频率都消失

补入对角项 $D\log(1-\rho)$ 后求和，固定 $\rho$ 取下极限得
$$
   \liminf\frac{1}{D^2}\sum_{i,j}\log|1-\rho u_i\bar u_j|
                                       \ge\tfrac12\log\rho .
$$
左端取极限前的表达式由绝对收敛展开恰等于
$$
       -\sum_{k\ge1}\frac{\rho^k}{k}
                         \left|\frac1D\sum_i u_i^k\right|^2 .
$$
所以固定 $k$ 的平方平均值上极限至多为 $-k\log\rho/(2\rho^k)$，再令 $\rho\uparrow1$ 得零。该估计只使用每个数自己的全部有理共轭，不要求所考察的度数相同。
