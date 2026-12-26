# 从二进首面到第二个尺度

## G158a　奇次幂的必要跳跃

仍在 [G155a](adic11.md) 中取 $\eta=0$，最初 $\delta=r=1$，用 $e_i$ 记此时的系数，$\nu(2)=1$。记
$$
  t=\max_i \frac{1-2\nu(e_i)}{2i-1},\qquad
  q=\max_i \frac{1-2\nu(e_i)}{2i} .
$$
两式均取 $i\ge2$，忽略零系数。$d$ 是取到第一个最大值的最大指标。这里 $q$ 仅表示赋值参数。由 G155 知 $0<q<t$。

**命题。** 若第一个最大值仅由偶数指标取得，且 $q\le1/4$，则存在奇数 $j$ 使
$$
              j\ge3d+3,\qquad
              \nu(e_j)\le3\nu(e_d)-1 .                         \tag{158a}
$$
例如，若所有 $e_i$ 都整，且没有一个 $e_i$ 的赋值严格介于零和 $1/2$ 之间，则不可能有解。确实 $t>0$ 要求存在单位系数，且最小的单位下标独自达到 $t$，此时 $q\le1/4$。(158a) 与整性相冲突。特别是对有理数系数的这一归一，至少要有一个偶分母。

## G158b　如何选取第二个尺度

令 $v$ 从 $t$ 连续下降到 $q$。对有理参数，可在有限扩张中取 $\nu(\ell)=v$，伸缩的另一参数 $k$ 满足
$$
             \nu(k)=m(v)=\min_i\{\nu(e_i)-1/2+i v\}.
$$
使用 $X=E_{\rm old}(\ell w)/(k\sqrt 2)$，有 $\nu(X)=0$。新 $\delta=\ell/k^2,\ r=\ell^2/k^2$。记
$$
              a=\nu(\delta)=v-2m(v),\qquad
              \nu(r)=a+v .
$$
从起点到终点，$a$ 严格增加，从零变为 $q$，且 $v\ge a$。全程 $0\le a\le1/4$。置 $U=D-\delta w-X^2/2$，这里 $D$ 是新参数下的多项式。方程 (155) 在此为
$$
\begin{aligned}
 0={}&-3U^2+2U\theta U+2UX\theta X-3\delta wU\\
   &+X^3\theta X+X^2\theta U+2\delta wX\theta X+2\delta w\theta U
        -r\delta w^3 .
\end{aligned}                                                   \tag{158b}
$$
下标 $0,1$ 仍表示偶、奇部分。在 $v=t$ 时已由 G155b 第一类得 $X_1,U$ 约化为零。取第一次达到下列任一条件的参数：
$$
  v=q,\quad \nu(X_1)=3a,\quad
  \nu(U_0)=2a,\quad \nu(U_1)=3a .
$$
这些量的比较只涉及连续分段线性函数。尤其 $U$ 等于原尺度下的 $D_{\rm old}-w-E_{\rm old}^2/4$ 伸缩后除以 $k^2$，无需选取随 $v$ 连续的根。零多项式对应正无穷，不会触发等号。所有断点及首次等号可取有理数。此时 $a>0$，且
$$
   \nu(X_1)\ge3a,\qquad
   \nu(U_0)\ge2a,\qquad
   \nu(U_1)\ge3a,\qquad
   \nu(r)\ge2a .
$$
因 $X$ 的某一系数必为单位，$A=\overline X$ 为非零偶次多项式。记 $d'=\deg A$，则 $d'\ge d$。这是因为随 $v$ 下降，取得最小值 $m(v)$ 的最大下标不减。比较同一对单项式也知 $\nu(e_{d'})\le\nu(e_d)$。

## G158c　剩余域的二次式

取以下各个约化：
$$
\begin{aligned}
  J=\overline{U_0/\delta^2},\qquad K=\overline{U_1/\delta^3},
  \qquad R=\overline{r/\delta^2},\\
  B=\overline{X_1/\delta^3},\qquad T=\overline{(\theta X_0)/\delta^4}.
\end{aligned}
$$
这里偶次幂求 $\theta$ 至少多给一个二因子，所以 $\nu(\theta X_0)\ge1\ge4a$。若 $T\ne0$，必须有 $a=1/4$，因而 $v=q$ 且 $R\ne0$，并且 $\deg T\le d'$。

在 (158b) 将奇部除以 $\delta^3$、偶部除以 $\delta^4$ 分别约化，得到
$$
            w J+A^2 K+A^3 B+R w^3=0,\qquad
                   J^2+wK+A^3 T=0 .                           \tag{158c}
$$
其中 $X^2$ 的奇部含显式因子二，$\theta U_0$ 的赋值至少 $1+2a>4a$。$X^3\theta X$ 的偶部只有 $X_0^3\theta X_0$ 可保留，因其余项含至少两个奇次因子或额外的二因子。$U^2$ 在偶部只保留 $U_0^2$。因此没有忽略在 $4a=1$ 上的项。

由于 $w^2\mid J$，置 $J=w^2 L$，从两式消去 $K$ 得
$$
      L+R+A^2 L^2 + A^5 T/w^4 + A^3 B/w^3=0 .
$$
$w^2\mid A,\ w^3\mid B$，故 $A^2\mid L+R$。写 $L=R+A^2 H$，得
$$
     A^4 H^2+H+R^2+A^3 T/w^4+A B/w^3=0 .
$$
若 $H=0$，在零处取值得 $R=0$，因而 $T=0$，进而 $B=0,\ J=K=0$。这违反至少一项首次达到等号。故 $H\ne0$。此时第一项次数为 $4d'+2\deg H$，第四项至多 $4d'-4$，第二、三项亦较低。因此 $B\ne0$，且 $j=\deg B=3d'+3+2\deg H$。

由 $B$ 的定义，$\nu(e_j)-1/2+jv=m(v)+3a$。给定 $m(v)=\nu(e_{d'})-1/2+d'v\ge0$，可得
$$
\begin{aligned}
 \nu(e_j)&=3-5\nu(e_{d'})-(5d'+j-3)v\\
          &\le 3-5\nu(e_{d'})-8d'v
            \le3\nu(e_{d'})-1\le 3\nu(e_d)-1 .
\end{aligned}
$$
这证明 (158a)。本论证保留了两个限制。若首次约化已经有奇次项，则 G155b 的 $U$ 不再约化为零。若 $q>1/4$，则偶次幂经 $\theta$ 所带的二因子不一定足以在筛选中控制其赋值。
