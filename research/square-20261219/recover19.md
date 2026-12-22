# 从一条恒等式无损恢复

## G289a　低端的两个等式

假设 G288a 的 (288)–(288a)。将 $E,G,A,C,F,\sigma,u$ 分别除以 $\kappa,\kappa^2,\kappa^2,\kappa^4,\kappa^3,\kappa^2,\kappa^3$，可在计算低项时取 $\kappa=1$。此时令 $\mathcal F$ 为 (288a) 左边减右边，直接取系数得
$$
 \begin{aligned}
        [w]\mathcal F&=8G_1,\\
        [w^2]\mathcal F\big|_{G_1=0}&=16E_2-8G_2+32u .
 \end{aligned}
$$
恢复缩放后，
$$
      G_1=0,\qquad G_2=2\kappa E_2+4u/\kappa .              \tag{289}
$$
于是 $Q'=(G-E^2+2wEE')/(4w^2)$ 是多项式，积分取 $Q(0)=0$，得 $\deg Q\le2n-1,\ Q_1=\kappa E_2+u/\kappa$。下文用 $e_j=E_j$。

## G289b　三个可能失解的位置

先取 $X_5=w^2$。用 $J_k=[L^k]D_aD_b$，从 $k=5$ 到一依次解
$$
   (k-1-2w\partial_w)X_{k-1}
         =J_k-k E' X_k+E X_k'-(k+1)Q'X_{k+1} .             \tag{289a}
$$
缺项按零。六次项已由 $X_5$ 满足。右端对 $w$ 的次数至多 $p-(n-1)(k-1)$，由 $E',Q'$ 的次数及 $J_k$ 的显式式子归纳即得。只在 $k=5,3,1$ 有零对角元，依次在 $w^2,w^1,w^0$。若右端相应系数为零，就把待定自由系数取零。这也相当于依次允许对 $X$ 减去 $Y^2,Y,1$ 的常数倍。

逐项给出所需的低次数据。$k=5$ 时 $J_5=2\kappa w$，右端为 $2\kappa w+2wE-5w^2 E'$，二次系数因 $E_1=0$ 为零。由 $k=5,4$ 得
$$
 \begin{aligned}
    X_4&=2\kappa w+4e_2 w^3+13e_3 w^4/4+O(w^5),\\
    X_3&=\kappa^2+\sigma w+(2\kappa e_2+5Q_1)w^2
                       +(3\kappa e_3+10Q_2/3)w^3+O(w^4).
 \end{aligned}
$$
$k=3$ 的右端一次项为 $2(\kappa Q_1-\kappa^2 e_2-u)=0$。用 $k=3,2$ 再得
$$
 \begin{aligned}
     X_2&=\kappa\sigma+(3\kappa Q_2+5\sigma e_2/2)w^2+O(w^3),\\
     X_1&=\pi-2\kappa u-3\kappa^2 Q_1+
                     (3\sigma Q_1-\kappa\sigma e_2)w+O(w^2).
 \end{aligned}
$$
这里 $J_3=\kappa\sigma-2uw,\ J_2=\pi-2\kappa u,\ J_1=-\sigma u$。最后 $k=1$ 的右端常数项为 $\sigma(\kappa Q_1-\kappa^2e_2-u)=0$，包括 $\sigma=0$ 的情形。故所有 $X_i$ 都能按次数界取为多项式。

## G289c　最后一个系数恰由标量式给出

现在行列式与 $D_aD_b$ 的差只可能是 $w$ 的多项式。配方后差仍与 $t$ 无关。比较 $t^4,t^2$ 如 G288b，两个奇数对角算子在 Laurent 多项式上可逆，故所得 $4c_3,16w^2 c_1$ 恰为给定的 $A,C$。所以该差乘 $64 w^4$ 就是 $\mathcal F$，由 (288a) 为零。由 G288c 得两个精确次数，完成恢复。

因此对于每个固定 $n$，(288) 与 (288a) 没有额外隐藏的可积性条件。这个充分性用到 $E_1=0$ 及 $\kappa u\ne0$。丢掉这些初值后，即使仍满足标量恒等式，也不能直接使用 G287。
