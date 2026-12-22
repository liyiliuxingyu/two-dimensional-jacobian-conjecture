# 单个常数项能保证多少正则性

## G331a　一个不指定次数行的局部问题

在 $\mathbb C((T))[Z]$ 取 $X=\sum x_l(T) Z^l,\ Y=\sum y_l(T)Z^l$。取正整数 $i,j$，$n=i+j-1$，整数 $m\ge2$，假定
$$
 \begin{gathered}
       J_{T,Z}(X,Y)=c Z^n,\qquad c\ne0,\qquad
          \operatorname{ord}x_i=0,\quad\operatorname{ord}y_j=1,\\
       \operatorname{ord}x_l\ge m(l-i),\qquad
       \operatorname{ord}y_l\ge 1+m(l-j).
 \end{gathered}                                                \tag{331}
$$
$x$ 行在 $l<i$ 时、$y$ 行在 $l<j$ 时对应不等式严格。零系数的阶为正无穷。G317a 若 $mi=a$，在尚未检查逆图正则性时即满足这些界。由 (317a) 展开，最低可能阶只来自 $X_a=w^i,\ Y_b=w^j$，低指数还要乘正次的 $\Phi(T)$。若 $mj=b$，先互换两个目标。

设 $x_0,y_0$ **至少一个正则**。下证若 $X,Y$ 尚有极点，则必存在互素正整数 $k,h$ 使
$$
       2\le k<i,\qquad h<j,\qquad
       1\le D=jk-ih\le i-k,\qquad k/D<m .                      \tag{331a}
$$
特别满足以下任一项时，一个常数项正则就保证全部正则。

- $i\le2$。
- $j$ 除以 $i$ 的余数为零或一。
- $i=4$，$j$ 除以四余二。

## G331b　沿连续尺度比较两个极阶

若只有一方有极，另一方的指数 $i$ 或 $j$ 项会在 $T^0$ 或 $T^1$ 处给出非常数项，按 G308a 矛盾。故若有极必双方都有。两个常数项也都正则。确实设 $y_0$ 正则。取正有理数
$$
                \lambda=\max_{l>0}\frac{-\operatorname{ord}y_l}{l}
$$
（对各个比值取最大），令 $Z=T^\lambda v$。$Y$ 正则且零阶项为 $v$ 的非常数多项式。若 $X$ 在此代入后有首项 $T^{-a}A(v)$，$a>0$，则 $J_{T,v}$ 有非零的 $T^{-a-1}$ 项，与 $c T^{(n+1)\lambda} v^n$ 矛盾。可在清分母后的 Puiseux 级数中直接取导。这证明 $x_0$ 正则，反向相同。

现在对 $0\le t<m$ 给 $Z$ 极阶 $t$，定义
$$
     E_X(t)=\max_l(lt-\operatorname{ord}x_l),\qquad
     E_Y(t)=\max_l(lt-\operatorname{ord}y_l).
$$
两者皆正。高于 $i,j$ 的项分别严格低于 $it,jt-1$。令
$$
   \beta=\max\left(
          \max_{l<i}\frac{-\operatorname{ord}x_l}{i-l},
          \ \max_{l<j}\frac{1-\operatorname{ord}y_l}{j-l}\right).
$$
于是 $0<\beta<m$，在 $t=\beta$ 两个极阶分别为 $i\beta,j\beta-1$。在 $0<t<\beta$ 有
$$
             E_X(t)+E_Y(t)>(i+j)t-1 .
$$
避开折点，设主项的 $Z$ 指数为 $k_0,h_0$。比较外积最高项可得
$$
           E_X(t)h_0=E_Y(t)k_0 .
$$
确实不消去时行列式极阶为 $E_X+E_Y+1-t$，严格大于 $nt$。两个指数均非零，因为常数项正则。故连续函数 $E_X/E_Y$ 在各开段均为常数，在整个闭区间也只取同一个值。

## G331c　整数约束与一次剪切

在零右侧第一段取 $k_0,h_0$，它们分别小于 $i,j$。把比值约分为 $k/h$。有正整数 $s,g$ 使
$$
     (E_X(0),E_Y(0))=s(k,h),\qquad (k_0,h_0)=g(k,h).
$$
在 $\beta$ 比较比值，得 $D=jk-ih>0,\ \beta=k/D$。而第一段的主项在 $\beta$ 也受上界约束，
$$
           sk+gk\beta\le i\beta,\qquad sD+gk\le i.             \tag{331b}
$$

若 $k=1$，则 $ih<j$，可以作 $Y\mapsto Y-c_0 X^h$，消去 $Y$ 在 $T$ 最低阶处的最高 $Z$ 次项。事实上 $E_Y(0)=h E_X(0),\ h_0=h k_0$。此操作不改变 (331)，因为 $X^h$ 的 $Z^l$ 系数阶至少 $m(l-ih)>1+m(l-j)$。两常数项仍正则。若消去后 $Y$ 正则，则 G308a 迫使 $X$ 正则，矛盾。否则按字典序，$Y$ 的极阶及该极阶的最高 $Z$ 次严格下降。重复有限次后必有 $k\ge2$。这就证明 (331a)。

写 $j=ai+u,\ 0\le u<i$，则 $D=uk-i(h-ak)$。若 $h-ak<0$，$D\ge i$，若为零则与 $k\ge2$ 及互素性矛盾。故 $h-ak\ge1$，于是 $u$ 至少为二。$i=4,u=2$ 时只可能 $k=3,\ h-ak=1$，却有 $D+k=5$，也不行。

特别在 $n=1,2,3,5$，全部 $i+j=n+1$ 都通过上述排除。$n=5$ 时除 $i\le2$ 外只须核查 $(3,3),(4,2),(5,1)$。这给 G308c 的丙行另一条证明，还覆盖短边七、$d=1$ 的同型系统。该推论只针对满足 (331) 的数据。
