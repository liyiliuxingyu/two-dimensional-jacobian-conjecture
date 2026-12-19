# 从保留直线得到次数差的进一步限制

## G250a　首面消失的次数

仍取 G249 的一个端。为简化式子，记
$$
    S=p+q,\quad C=B_c,\quad \Delta=A_c-B,\quad
    \theta=\beta/q,\quad Z=r-k-S\theta\ge0 .
$$
这里 $Z$ 暂表示一个非负有理数。所用权是在展开 $U(c+X,y)$ 后给 $X,y$ 分别赋 $-k,r$。最高权记为 $p W$，允许 $W$ 先为有理数。直线 $x=c$ 上的最高项与全局 $y$ 最高次的最低 $X$ 项给
$$
              W\ge C r,\qquad W\ge B r-A_c k.               \tag{250}
$$
在 G249 的加权图上将 $w$ 的极阶除以 $qL/\beta$。记 $X,y$ 的首系数为 $\xi,\eta$，都是非零元，可视为小盘上的亚纯函数。将首面多项式中的 $X$ 换成 $\xi$，得一个关于 $y$ 的非零多项式 $G$。同一 $y$ 次数在首面上只能有一个 $X$ 次数，故不会整项消失。其最高次数至多 $p B$，最低次数至少 $p C$。设 $\eta$ 是 $G$ 的 $j$ 重根，若非根令 $j=0$。则
$$
                         j\le p(B-C).
$$
因为 $\eta\ne0$，零根的次数不能计入该重数。在本步不能把 $p C$ 换成零。

用 $D_x=\partial_y$ 作用 $j$ 次，按精确首项，$D_x^j U$ 的极阶为 $pW-jr$。另一方面 G243c 的逐次外积估计给上界 $p\theta-j(k+S\theta)$。合并得
$$
                 W\le\theta+(j/p)Z\le\theta+(B-C)Z .          \tag{250a}
$$
这里用 G249a 确保加权图中的 $k,r$ 恰为与所取端同一比例的阶。因为 $Cr>\theta$，必有 $j>0$ 及 $Z>0$。这还说明 (249) 的第一式实际上严格。

## G250b　逐端和逐根消元

把 $r=k+S\theta+Z$ 代回，得到两条同时成立的不等式
$$
 \begin{aligned}
   (B-2C)Z &\ge Ck+(SC-1)\theta,\\
   \Delta k &\ge (SB-1)\theta+CZ .                            \tag{250b}
 \end{aligned}
$$
于是 $B>2C\ge2$，并且
$$
  \big(\Delta(B-2C)-C^2\big) k
       \ \ge\ (B-C)\big(S(B-C)-1\big)\theta.                 \tag{250c}
$$
尤其 $\Delta(B-2C)>C^2$。按 $c$ 求和，$\sum k=p(B-T_c)$，$\sum\theta=M_c/q$，得
$$
 M_c\le pq\,
 \frac{\big(\Delta(B-2C)-C^2\big)(B-T_c)}
      {(B-C)(S(B-C)-1)}
 \le pq\,\frac{\Delta(B-2C)-C^2}{S(B-C)-1}.                 \tag{250d}
$$
另一个核对次序是先用 $\sum Z=p(\Delta+T_c-S_c)-S M_c/q$。把 (250b) 两行分别求和，令 $E=S(B-C)-1$，可得
$$
 \begin{aligned}
 E M_c &\le pq\big((B-2C)(\Delta+T_c-S_c)-C(B-T_c)\big),\\
 E M_c &\le pq\big(\Delta(B-T_c-C)+C(S_c-T_c)\big).
 \end{aligned}                                              \tag{250e}
$$
将两行按 $C$ 和 $B-2C$ 加权相加就是 (250d) 的第一界。若已知 $J_c$ 的各条接触数据，可直接取 (250e) 较小者。

## G250c　总上界及其限制

对 $C\ge1$，$B>2C$，有
$$
  \frac{\Delta(B-2C)-C^2}{S(B-C)-1}
       \le \frac{\Delta(B-2)-1}{S(B-1)-1} .
$$
分开看正项和扣项即可。正项的交叉相乘之差为 $\Delta(C-1)(SB-2)$，扣项的分子递增、分母递减。以 $b_+$ 表示 $P$ 的不同高重根数，$b_+\ge1$。总和满足
$$
 \begin{aligned}
  m&\le pq\,
       \frac{(B-2)(A-B b_+)-b_+}{(p+q)(B-1)-1},\\
  \boxed{\quad m\le pq\,
       \frac{(B-2)(A-B)-1}{(p+q)(B-1)-1},
        \qquad B\ge3 .\quad}                                \tag{250f}
 \end{aligned}
$$
第一行用到 $\sum_{\rm high}\Delta\le A-B b_+$，每个低重根还可以再扣其 $A_c$。推导中不要求 $Z$ 的有限部分只有一条真分歧轴，不限制各像的参数次数，也没有忽略原源曲线上未落在非固有值集的点。

**与已有上界核对。** [Makar-Limanov，第 10 页](https://arxiv.org/pdf/2106.06869#page=10) 对其梯形正规化给出函数域次数严格小于正文所列的次数差表达式。以本章高权为 $x$，将该文的两源变量交换，并把该文较小目标多项式的两顶点指数换成 $q B,q A$，取另一方的比为 $p/q$，对应右端是
$$
                       pq(A-B)\,\frac{A}{(p+q)A-1}.
$$
(250f) 的第二个右端比它小。事实上先丢掉分子的负一，仍有
$$
       \frac{B-2}{S(B-1)-1}<\frac1S<\frac{A}{SA-1}.
$$
这一对照只比较相同矩形和比值下的数值界。本文论证不调用该文的边分类。估计仍可随 $A-B$ 任意增长，不能凭这条上界完成一般猜想。
