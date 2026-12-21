# 零阶方程的解

## G1034a　确定中心的尺度

给定 $\lambda,\Gamma\ne0$。取 G1020 的首一 $F$ 及对应的 $L$，先平移使 $\sum_i k_i u_i=0$。有非平凡旋转时本来就满足中心条件。记 $[z^\ell]L=\Lambda\ne0$。在无穷处比较 (1020) 得
$$
           \Lambda F^\theta-L=\frac{z}{\ell-1}+O(1) .
$$
确实左侧最高次已低于 $\ell$，代入算子 $d/dz-\theta F'/F$ 得常数 $-1$，故最高次恰为一，首系数如上。

把 $F,L$ 换成 $\beta^n F(z/\beta),\beta L(z/\beta)$，方程不变，$\Lambda$ 乘 $\beta^{1-\ell}$。所以可以取 $\beta\ne0$，使新的 $\Lambda=\lambda/((\ell-1)\Gamma)$。置 $L_*=(\ell-1)\Gamma L$，则
$$
        \lambda F^{\theta-1}-L_*/F
                        =\Gamma z^{1-n}+O(z^{-n}) .           \tag{1034}
$$

## G1034b　给子簇的非零数

$L_*/F$ 在 $u_i$ 恰有 $k_i-1$ 阶极点，$k_i=1$ 时无极点。置
$$
       L_*/F=[\lambda F^{\theta-1}]_{\ge0}
                -\sum_{i,h}\frac{m_{y_i,h}}{(z-u_i)^{h+1}} .
$$
这唯一确定各 $m$，其中 $m_{y_i,k_i-2}\ne0$。由 (1034) 取与 $p$ 乘积的一次负幂便是 (1033a)。可以继续对每个子簇应用相同构造。需要注意这里的主部带负号，而 (1033a) 中是加号。
