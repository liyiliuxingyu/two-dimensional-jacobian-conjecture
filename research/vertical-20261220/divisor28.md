# 无需求出全部首部环的整除测试

## G566a　恢复同一个首面

取 (565a)，重做 (555)。各组的 $\Phi/W^q$ 仍在固定中心的旋转下不变，要求最终旋转的阶整除 $\delta$。组贡献 $pqm\lambda$，域次数为 $qmr$，故 (555) 原式仍成立。唯一轨道的严格截断分母为 $K$，因为 $A=mK$。平移 $x$ 后令 $k/K$ 为首正指数，保持 $x^2y$ 沿轴的常数 $c_0$。记
$$
       C=aK-mk=m(r-k)+1\ge1,\qquad g=\gcd(K,k) .
$$
正性由 $x=0$ 上 $U$ 的次数 $qC$ 得到。前卷的平行线结论同时保证该次数非零。取权 $(-k,K)$，根的乘积给
$$
\begin{aligned}
       w_*&\propto y^C(x^{K/g}y^{k/g}-c_1)^{mg},\\
     (P_0)_*&\propto y^{r-k}(x^{K/g}y^{k/g}-c_1)^g,
                     \qquad c_1\ne0 .                        \tag{566}
\end{aligned}
$$
这是 G555b 在一般 $a$ 下的版本，$g$ 整除 $C$，但此处没有把它换成 $\gcd(k,C)$。

## G566b　只测试一个正则函数

在有理函数的代换
$$
            x=A_1/B_1^a,\qquad y=B_1^m,\qquad
                   \rho(A_1)=C,\quad\rho(B_1)=K
$$
下，$x$ 的权为 $-mk$，$y$ 的权为 $mK$，原权同时乘了 $m$。因 $K-2k>0$，$z=x(x^2y-c_0)^a$ 首项为 $A_1^m$。由 (566) 和 $aK=mr+1$，
$$
     w_*\propto P^{mg},\quad (P_0)_*\propto B_1^{-1}P^g,
     \quad P=A_1^{K/g}-c_1 B_1^{C/g},\quad
          dx\wedge dy=m B_1^a\, dA_1\wedge dB_1 .
$$
这一代换只嵌入到更大的有理函数域。对原域中的 $z$ 计算 $wT^{-1}\{w,-\}$，按最高可能权取项的算子为
$$
            \mathrm{const}\cdot P^{(2m-a)g-1}
               (P_{A_1}\partial_{B_1}-P_{B_1}\partial_{A_1}).
$$
这是直接在代换后求导，分母中 $T$ 的因子 $B_1^{-a}$ 被外积抵消。若 $C/g>1$，因 $0<k<K$ 还有 $K/g>1$。仍可用 G557b 的非负系数迭代，证明 $z$ 永远不被消灭。每步的最高可能权项都非零，因此每步真是首部。另一方面 $z\in\mathcal O(\mathcal Z)$，倒置 $w$ 后是关于 $Y$ 的多项式，矛盾。故
$$
                  C=g,\qquad C\mid k,\qquad C\mid K .          \tag{566a}
$$
这个证明没有先假定 $C<K$。

## G566c　两个因数的剩余类

将 $aK-mk=C$ 除以 $C$。因 $2a=m-1$，存在正整数 $\alpha$ 使
$$
        K=(m\alpha-2)C,\qquad k=(a\alpha-1)C,\qquad
                             C\equiv1\bmod m .                \tag{566b}
$$
例如 $m=3$ 时 $\alpha\ge2$，相对于 (557a) 的参数平移一。若 $a>1,C>1$，则 $K\ge(m-2)(m+1)$。由 $r=(aK-1)/m$ 于是
$$
                   C>1\quad\Longrightarrow\quad
                     r\ge a(m-1)-1 .
$$
确实 $(m-2)(m+1)=m(m-1)-2$ 且 $2a+1=m$。另由 $a\mid r+1$，最小的算术候选是 $r=a-1$，以下还要检查它。
