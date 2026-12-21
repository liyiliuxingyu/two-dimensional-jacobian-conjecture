# 在共同伸缩方向重复同一试验

## G658a　首式参数的选取

取 $x=H,\ z=U/H^q-X_0$，以一般 $z$ 令 $x\to\infty$。二次方程给
$$
             Z\sim C x^{(qj+\ell)/2} z^{j/2}.
$$
因此在开根后系数域包含于 $\mathbb C(z^{1/2})$，$j$ 偶时仅需 $\mathbb C(z)$。按 G522b、G525，在每个根上有
$$
       V\sim x^p v(z),\qquad
       v(z)=Y_0\sum_{i=0}^b \binom{p/q}{i}(z/X_0)^i .
$$
两个因子相同时也如此。按 $x,z$ 取外积，(521a) 给出
$$
          \omega\sim C' x^{p+q-1} z^b\, dx\wedge dz.
$$
因为 $q(X_0+z)v'-pv$ 只有最高项且非零。此处 (243a–b) 的 $\rho(U)$ 与 $c-1$ 之比为 $q/(p+q)$，故 $t$ 又只有常数有限剩余。写
$$
                t-\gamma'\sim H^{-R} T(z),\qquad R>0 .
$$
对每个 $a\ne0$，在 $z=a$ 的每个提升点以 $H,\ U-(a+X_0)H^q$ 测试 G656a。$d_0=q<p+q-1$。于是 $T$ 在开根线上至多在零和无穷有零极点，$T\propto z^\nu$，允许半整数幂。

## G658b　三个单项式中的两个乘子之和

用 G656b，$S=p+q,\ \rho=-b-1$，测试 $H,\ U-X_0H^q$ 及 $V$ 的最高 $z$ 次项。得
$$
 \begin{gathered}
    E=(p+q)\nu+R(b+1)\ne0,\qquad
    \frac\nu E,\quad\frac{q\nu+R}E,\quad\frac{p\nu+bR}E
                                           \in\mathbb Z_{\ge0}.
 \end{gathered}
$$
后两数之和为一。写 $p\nu+bR=b(q\nu+R)+(p-qb)\nu$。

- 若 $\epsilon=1$，则 $p-qb=-r$。第二数为零时，第三数不能为正，故第三数为零。于是 $\nu=-mR/(qm-1)$。
- 若 $\epsilon=0$，则 $p-qb=1$。第二数为一时，第三数不能为零。故第二数为零，$\nu=-R/q$。

置 $N=-\nu>0$。得到
$$
          t-\gamma'\sim C' H^\alpha (U-X_0H^q)^{-N},
       \qquad
       \alpha=\begin{cases}N/m&\epsilon=1,\\0&\epsilon=0,\end{cases}
       \qquad R=qN-\alpha .                                  \tag{658}
$$
此处尚未把 $N$ 与前章的 $M$ 认作同一个数。
