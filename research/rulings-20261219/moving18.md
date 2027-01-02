# 横截面上的首个变系数

## G245a　一个常微分方程

仍写 $dU\wedge dV=dt\wedge dy$，$U,V\in\mathbb C(t)[y]$。令 $n=\deg_y U\ge2,\ n'=\deg_y V\ge2$，记首项系数 $p_n,p'_{n'}$，这里第二个多项式的撇号只用作区分。比较 $y^{n+n'-1}$ 系数，得到
$$
                     (p'_{n'})^n=\text{常数}\cdot p_n^{n'} .
$$
设 $p=p_n$ 为多项式，$d=\deg p$。在 $\lambda^n=p$ 的代数扩域上，于 $y=\infty$ 取 $Y=U^{1/n}$，选首项为 $\lambda y$ 的根。逆展开
$$
          y=\lambda^{-1}Y+c_0+\sum_{i\ge1}c_{-i}Y^{-i},\qquad
          V=\sum_{j\le n'} v_j Y^j .
$$
这些是形式 Laurent 级数。$v_j\lambda^j\in\mathbb C(t)$，因为改用 $Y/\lambda$ 作首一变量时全部系数均在该域。沿固定 $Y$ 求导，得
$$
            \left.\partial_t V\right|_Y
                       =-\frac{\partial_Y y}{nY^{n-1}} .
$$
故 $j>1-n$ 时 $v_j$ 为常数，$v_{1-n}'=-1/(n\lambda)$。有限代数函数域的导数常数域仍是复数域。置 $R=-n\lambda v_{1-n}$，由 $\lambda^n=p$ 可知 $R$ 是有理函数，满足
$$
                        R'-\frac{p'}{np}R=1 .                \tag{245}
$$
从此处起撇号表示导数。此式不需要猜测高于首项的幂次是否连续。

若 $R$ 在有限点有极，写 $a=\operatorname{ord}p\ge0$，则最低项系数乘上 $\operatorname{ord}R-a/n<0$，不能消去。因此 $R$ 是多项式。每个 $p$ 的根必为 $R$ 的零点，否则 (245) 有极。在任何 $R$ 的零点 $b$，令 $a_b=\operatorname{ord}_b p$，比较常数项，得
$$
       a_b\ne n,\qquad R'(b)=(1-a_b/n)^{-1}.                 \tag{245a}
$$
特别所有这些零点单纯。若 $d>0$，$R$ 非常数。若它一次，则 $p$ 只有一个不同根且 $d\ne n$。若次数 $\ell\ge2$，比较无穷首项强迫 $d=n\ell$。故 $d=n$ 对任何这类坐标对都不可能。

## G245b　有限根的整数约束

定义
$$
       h=\gcd\bigl(n,\{j>1-n:v_j\ne0\}\bigr),\qquad
       P_0=p^{h/n}.
$$
由于每个上述 $j$ 都使 $\lambda^j$ 有理，$P_0=\lambda^h$ 可取成多项式。对任意复数 $z$ 令 $\alpha_z=\operatorname{ord}_z P_0=h a_z/n$。由 (245) 有
$$
         \frac{d_{\rm ext}(R^h/P_0)}{R^h/P_0}
                           =h\,\frac{dt}{R}.                \tag{245b}
$$
当 $d>n$ 时，$Z_0=R^h/P_0$ 非常数。在有限处，极点恰为 $\alpha_b>h$ 的根，次数为 $\alpha_b-h$。其余 $R$ 的根为零点，次数为 $h-\alpha_b$，包括 $\alpha_b=0$ 的情形。若 $R$ 一次，则在无穷有零点。若 $\ell\ge2$，在无穷取有限非零值，并且由 (245b) 得该处局部次数 $\ell-1$。所有其他有限非零值处在有限底上都无分歧。

令
$$
                L=\sum_{\alpha_b>h}(\alpha_b-h) .
$$
这正是 $Z_0:\mathbb P^1_t\to\mathbb P^1$ 的次数。若 $\ell\ge2$，在 $R$ 的 $\ell$ 个不同根处还有
$$
       \sum_{R(b)=0} (h-\alpha_b)b^j=0
                 \quad(0\le j\le\ell-2).                    \tag{245c}
$$
这来自 (245b) 的部分分式在无穷按 $t^{-1}$ 展开。没有要求 $R$ 的每个根都是 $p$ 的根，也没有把 $h$ 当成 $n,n'$ 的最大公因数，两者可以不同。

## G245c　次数 $L$ 是覆盖度的下界

在 G244 的几何情形下有
$$
        L\le m,\qquad
        m\le\sum_{b\in B}(\alpha_b-h)(n-N_b)/h .             \tag{245d}
$$
上界即 (244c)。这里独立说明下界。

取一般常数 $\gamma\ne0$，选择目标值
$$
       U=Y_0^n,\qquad
       V=\sum_{j>1-n}v_jY_0^j+\gamma Y_0^{1-n}
$$
而令 $Y_0$ 趋向无穷。取方程 $Z_0(t)=(-n\gamma)^h$ 的 $L$ 个不同根。可使它们都是有限底值，避开所有退化值、$p$ 的根以及一般纤维坐标不平凡的有限例外。每一点附近取 $\lambda$ 的解析分支，须使所有常系数 $v_j$ 取到同一组指定值。可从最初一般点沿避开有限点的路径延续同一根，并保持其展开中的这些复常数不变。

此时 $v_{1-n}^h=(-1/n)^h Z_0$，故 $v_{1-n}$ 与 $\gamma$ 只差一个 $h$ 次单位根。将该点附近的 $\lambda$ 换为 $\zeta\lambda$，$\zeta^h=1$，则所有 $j>1-n$ 的常数仍不变，$v_{1-n}$ 乘 $\zeta^{n-1}=\zeta^{-1}$。故可选使其等于 $\gamma$。固定 $Y=Y_0$ 后，局部逆级数对 $Y_0^{-1}$ 收敛，这是首一参数在无穷的解析逆函数定理。将 $V$ 减去同一常数系数部分并乘 $Y_0^{n-1}$，所得函数关于 $t,Y_0^{-1}$ 在所选点解析，极限 $v_{1-n}(t)$ 导数非零。隐函数定理遂给每个根附近一组原像，互相不同。目标点可以取在一般开集内，因为同时改变 $\gamma,Y_0$ 给支配的二参数族。得下界。

在 (244) 下 $B$ 非空，若各 $N_b\ge1$，(245d) 还推出 $h<n$。实际上 (245d) 中两端可以差很多，未推出等号。
