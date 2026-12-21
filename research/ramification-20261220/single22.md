# 同一二重像下所有极阶相等

## G393a　只对长边方向作假设

取 [G247](../rulings-20261219/rectangle18.md) 的矩形反例及 [G366](../orbits-20261220/group21.md) 的循环商，允许群阶 $d=1$。使用
$$
   X=x-c_0,\quad t=X^d,\quad
   w=X(y-H_0(X))/d,\qquad dU\wedge dV=dt/t\wedge dw .
$$
记长短边为 $A>B$，顶点 $p(A,B),q(A,B)$，$p>q>1$ 互素，$\Delta=(A-B)/d$。设**全部** $x$ 极轴在商上都以指数二支配同一条像 $\mathcal B$，它的本原参数次数为 $pK,qK$。不排除其他方向另有真分歧像。若已经在固定 $p,q$ 下取 $A+B$ 最小，且商只有一条真分歧像、经线是若干换位之积，则由 G367 和 G365 正好满足这里的假设。

记商上这些轴共有 $k$ 条，极阶 $R_i=-\operatorname{ord}_{C_i}t$。G369c 给 $f_{C_i}=1$ 且 $W$ 沿这些轴光滑。因此 G366 的 $G_i=1$，对应根图是
$$
              t=\rho^{-R_i},\qquad w=a_i\rho+\rho^2 v .
$$
$R_i>1$ 时 $a_i\ne0$。取所有旋转后共有 $n=\sum_i R_i$ 个末组，每组大小 $K$，于是 $B=nK$。标号 $\ell$ 现在遍历这 $n$ 个末组，写 $\sigma_\ell=1/R_i$，$a_\ell$ 为带旋转的系数。同一尺度的系数各不相同，因若相同，固定一般 $U=u$ 时在同一截断后的剩余多项式及其 $pK$ 个单根都相同，给出同一末组。

## G393b　一个严格递增的式子

沿 $t\to\infty$，$U$ 关于 $w$ 的次数是 $pB$，最高次系数首项为非零常数乘 $t^{p\Delta}$。在共同开根域中，$U-u$ 的第 $\ell$ 组根有形式
$$
          w=a_\ell t^{-\sigma_\ell}
                   +t^{-2\sigma_\ell}(\beta+o(1)).
$$
$\beta$ 取相应剩余方程的各单根。任意不同组之间的差阶按 $t^{-1}$ 计为 $\min(\sigma_\ell,\sigma_j)$。可能的零系数只能出现于 $\sigma=1$，所以不影响这条规则。代入第 $\ell$ 张图的一般 $v$，$U-u$ 在零线既有限又非零。逐个线性因子计阶，就得
$$
            \frac{\Delta}{K}
           =\sigma_\ell+\sum_{j=1}^n\min(\sigma_\ell,\sigma_j).
                                                               \tag{393}
$$
右边作为 $\sigma_\ell$ 所在自变量的函数严格递增，故所有 $R_i$ 有同一个值 $R$。于是
$$
      \boxed{\quad n=kR,\qquad B=nK,\qquad
              \Delta=(n+1)K/R,\qquad R\mid K .\quad}            \tag{393a}
$$
最后用 $\Delta$ 整及 $(n+1,R)=1$。这个证明也包括单叶 $n=1$。单叶时 $R=1,\ \Delta=2B$，由 G366a–c 得原极轴唯一，$r=f=1,\ e=2d$，正是 G356 的设定。以下的临界值论证要求 $n>1$。

## G393c　同一张展开图

置 $P=pK,\ Q=qK$，取
$$
        t=\rho^{-R},\qquad w=\rho z,\qquad
        H(z)=\prod_{\ell=1}^n(z-a_\ell),\qquad
                         J_{\rho,z}(U,V)=-R .
$$
由上段乘积比较，$U,V$ 在 $\rho=0$ 的极阶分别为 $P,Q$，首项为非零常数乘 $H^P,H^Q$。$H$ 无重根，$R>1$ 时为 $z^R$ 的多项式。进一步有
$$
       U=\sum_{j=1}^P A_j(z)(H(z)/\rho)^j+U_0(\rho,z),
          \qquad A_P\in\mathbb C^*,                          \tag{393b}
$$
其中 $A_j,U_0$ 都是多项式，$V$ 有同样形式。事实上 $z=a_\ell+\rho v$ 时 $U$ 正则。对每个 $v^m$，来自不同 Laurent 次数的项有不同 $\rho$ 阶，故 $\rho^{-j}$ 系数在每个 $a_\ell$ 都至少有 $j$ 重零。$H^j$ 遂整除该系数。这个整除使下章在分裂点本身也可比较各系数。
