# 分歧曲线的本原性和有限交数

## G319a　无穷处相消后的第一项

用 [G317](cover20.md) 记号，写 $P=X_0,Q=Y_0$，$c=[w^p]P\ne0$。在 $T=\infty$ 令
$$
             L=\xi/T,\qquad X(L,w)=\bar X(T).
$$
这里 $\xi$ 是独立变量。存在唯一 $w/T^N=-\alpha+O(T^{-1})$ 的形式解，且 $w/T^N\in\mathbb C[\xi][[T^{-1}]]$。除以 $T^{Np}$ 后零次方程是 $c(w/T^N)^p=c(-\alpha)^p$，所选根的导数为非零常数，故逐项解出时各阶只除以这个常数。解在 $\xi=1$ 时为 $w=-\Phi(T)$。沿解支求导，
$$
 \begin{aligned}
       \left.\frac{dY}{d\xi}\right|_X
       &=-\frac{\epsilon H^n}{T X_w}\\
       &=T^{N-1-Np}
          \left(C(1-\xi^N)^n+O(T^{-1})\right),\\
       C&=-\frac{\epsilon\alpha^n}{p c(-\alpha)^{p-1}}\ne0 .
 \end{aligned}                                                \tag{319}
$$
这一式在形式 Laurent 环内成立，直接按 $\xi$ 的多项式逐项积分。令
$$
       I_{N,n}=\int_0^1(1-u^N)^n\,du
               =\prod_{s=1}^n\frac{Ns}{Ns+1}>0 .
$$
末式由一次分部积分归纳即得。若终点 $\xi=\rho+O(T^{-1})$，其中 $\rho=0$ 或 $\rho^N=1$ 且 $\rho\ne1$，由二项式展开，首项积分系数恰为
$$
                     C(\rho-1)I_{N,n}\ne0 .
$$
故目标 $Y$ 在两个端点的差以 $T^{N-1-Np}$ 为首幂。所用负指数使粗略比较最高次不足以判定差是否为零。

## G319b　临界直线没有多重参数化

取差商
$$
       L_X=\frac{\bar X(U)-\bar X(T)}{U-T},\qquad
       L_Y=\frac{\bar Y(U)-\bar Y(T)}{U-T}.
$$
对 $T$ 趋于无穷，$L_X=0$ 有 $Np-1$ 支，$U/T$ 分别以 $\zeta^{Np}=1,\ \zeta\ne1$ 为首项。首根两两不同，故都能在 $\mathbb C((T^{-1}))$ 中求出。若 $\zeta^N\ne1$，则 $\zeta^{Nq}\ne1$，因为 $p,q$ 互素，故 $\bar Y(U)-\bar Y(T)$ 首幂为 $T^{Nq}$。余下 $N-1$ 支取 $\xi=T/U$，有 $-\Phi(U)/T^N\to-\alpha$，由 G319a 的唯一性，这恰是其选定解支。因此差的首幂为 $T^{N-1-Np}$，仍非零。

于是两差商对 $U$ 的结式非零，特别 $\mathcal D\to\mathcal B$ 一般一对一。它是有限映射，故 $\mathcal D$ 就是 $\mathcal B$ 的正规化。在有限处两差商的总交数（含对角线）恰为
$$
 \begin{aligned}
 S_{\mathcal B}
   &=(Np-N)Nq+(N-1)(N-1-Np)-(Np-1)\\
   &=N^2(pq-p-q)+(N-1)^2+1 .                                   \tag{319a}
 \end{aligned}
$$
分母 $U-T$ 每支贡献一次。总交数等于结式次数，是因为 $L_X$ 对 $U$ 的首系数是非零常数，模去 $L_X$ 得有限自由 $\mathbb C[T]$ 模，乘 $L_Y$ 的余核长度等于行列式次数。故有序参数对、切触重数以及对角线上的交长都已计入。上述计算推广了 [G153h](../abel-20261215/torse11.md) 的一次零除子情形，不需要先分类所有秩零点。

## G319c　第二条像曲线

$\mathcal E$ 的参数化 $(P(w),Q(w))$ 有互素次数 $p,q$，所以也本原。例如用同样的差商，第一分量的非平凡首根 $\zeta^p=1$ 均使第二分量首项不相消。由 $F$ 在 $\mathcal A$ 上无分歧，无对角交点，故不同有序参数的自交总数为 $(p-1)(q-1)$，仍按交长计。

对 $\mathcal B,\mathcal E$ 取两个普通差 $P(w)-\bar X(T),Q(w)-\bar Y(T)$。前一式的 $p$ 个根中，有 $p-1$ 个给后式首幂 $T^{Nq}$，因为 $w/T^N$ 的首项为 $-\alpha$ 乘非平凡 $p$ 次单位根。剩下一根正是 (319) 取 $\xi=0$，故后式首幂为 $T^{N-1-Np}$。结式非零，故 $\mathcal E\ne\mathcal B$，而且
$$
       S_{\mathcal B,\mathcal E}
          =(p-1)Nq+N-1-Np=N(p-1)(q-1)-1 .                   \tag{319b}
$$
这就是有限处的总交数。两参数化都是正规化，每对局部分支的归一参数给出相应的局部交长。等价地也可先对 $w$ 消元得到 $\mathcal E$ 的既约方程，再代入 $\mathcal D$。本原性保证该方程不带额外幂次。作为核对，(319a) 与 (319b) 给 $S_{\mathcal B}=N S_{\mathcal B,\mathcal E}-(N-2)$。

特别在 G306 甲行，$\mathcal E$ 确为另一条非固有值分量。它的一般点有一个遗失的无分歧原像，而 $\mathcal B$ 的一般点有一个遗失的指数四原像。临界直线的本原性并不保证像没有自交。
