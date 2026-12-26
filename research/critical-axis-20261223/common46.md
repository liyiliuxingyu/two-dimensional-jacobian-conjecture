# 合数边数也能使用的一阶方程

## G1821a　把公共部分单列

回到 G1812 中已归一化的方程对。反设所问的参数无限，则 G1813、G1819 给出
$$
 \begin{gathered}
       k<g<2k,\quad D=gh,\quad R=2k-g>0,\\
       E_+=C_0\sqcup a\mu_g,\qquad E_-=C_0\sqcup b\mu_g,
        \qquad a,b\in\mu_D,\quad |C_0|=R.
 \end{gathered}
$$
这里用 $R$ 表示公共部分的大小，与 Laurent 坐标无关。$a^g\ne b^g$，故 $(a/b)^g$ 的阶 $e$ 是 $h$ 的一个大于一的因子。固定任一个素因子 $Q\mid e$。不要求 $\gcd(g,h)=1$。重复 G1815a 得
$$
 \sum_{u=1}^{h-1}(a^{gu}-b^{gu})S_{n-gu}(C_0)
     \left(\frac1{gu}+\frac1{D+n-gu}\right)=0,
              \qquad 1\le n\le k .                            \tag{1821}
$$

## G1821b　需要检验的首个非零幂和

令 $\nu$ 为 $S_\nu(C_0)\ne0$ 的最小正下标。它存在且至多 $R$，由对数导数可知，否则 $\prod_{\xi\in C_0}(1-\xi t)$ 恒为一。由 G1811a 的分圆共轭性，$S_{\gcd(\nu,D)}(C_0)\ne0$，所以 $\nu\mid D$。若 $2\nu>R$，上述乘积从正一次到 $\nu-1$ 次全为零，由单位圆上的系数对称，除常数和最高项外其余系数都为零，此时 $\nu=R$。故只须检验
$$
           \boxed{\quad\nu\mid D,\qquad 2\nu\le R
                                 \quad\text{或}\quad \nu=R .\quad} \tag{1821a}
$$
后一种也要求 $\nu\mid D$。
