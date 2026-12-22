# 零纤维条数的统一界

## G399a　首条边控制全部负幂

沿用 G398。记 [G251](../rulings-20261219/edges18.md) 的第一条边在 $X=0$ 的斜率为 $\sigma>1$，辅助整数为 $l$。由 G365 与 G394c，
$$
         n\nu\mid l,\qquad
         1\le B_{c_0}<B/l\le K/\nu,\qquad
              \nu\mid K,\qquad K\ge2\nu .
$$
定义
$$
       \lambda=\frac{\sigma-1}{d}
               =\frac{\Delta l}{B(l-1)}
               =\frac{(n+1)l}{nR(l-1)} .                     \tag{399}
$$
第二式用 $A_{c_0}=A$ 及 $B\sigma-A=B(\sigma-1)/l$。若 (398) 的 $P_i$ 非零，记其极阶为 $b_i$。则
$$
                         1\le b_i\le a_i\lambda .
$$
确实原层上 $Xy$ 在任一零线上按 $X$ 计的极阶至多 $\sigma-1$，用 G365a 的第一面估计，原线也满足。由 (352c)，$d w=X(y-H_0)$ 恰为群下 $Xy$ 的平均。$X$ 只变常数倍，各线置换，故同样的界适用于 $d w$，也适用于 $XH_0$。换成 $t=X^d$ 即得。

对于 $R>1$，若非零截断有 $a_i\le R-1$，则
$$
               (n-R+1)l\le nR .
$$
而 $n\ge R,\ l\ge n\nu\ge nR$。这只可能在
$$
             k=1,\quad n=R=\nu,\quad l=R^2,\quad
              \lambda=1/(R-1),\quad a_i=R-1,\quad b_i=1 .   \tag{399a}
$$
除这种特殊参数外，全部非零截断都有 $a_i\ge R$。$R=1$ 时显然也有此界。零截断至多一条，故在普通参数下
$$
                  RT-(R-1)\le S_0\le kRK-1,\qquad
                              T\le kK .                       \tag{399b}
$$

## G399b　特殊参数下的旋转计数

假设 $R\ge2$ 且 (399a) 的四个参数等式成立。称非零截断中 $a_i=R-1$ 的条数为 $j$，零截断条数为 $\epsilon\in\{0,1\}$。则
$$
       (R-1)j+\epsilon\le R^2,\qquad
                  S_0\ge RT-j-(R-1)\epsilon .                \tag{399c}
$$
第二式由每项下界得到。说明第一式时，令
$$
                       t=u^{R-1},\qquad w=u^{-1}Z .
$$
按 $u$ 在零处取最高极项。$U$ 的这一项为
$$
        \text{常数}\cdot u^{-pK/R}\,\widehat H(Z)^p ,
$$
其中 $\widehat H$ 次数为 $B$，且不同根数至多 $l$。为核对它，开共同根取 $X=u^{(R-1)/d}$，则
$$
           X^\sigma y = d Z + X^\sigma H_0(X) .
$$
右端第二项有极限，由 G399a 的平均界。故 G251 的第一面只经过非退化仿射换元，极阶除以 $p$ 为 $(R-1)(B\sigma-A)/d=B/l=K/R$。不同根数界由 G251b 中每个根都是同一 $l$ 次多项式的根给出，重数无需一致。

现在每条所计的非零截断形如 $P_i(u)=\beta_i/u$，所以代入 $Z=\beta_i+u^2 v$ 后有限，强迫 $\widehat H(\beta_i)=0$。同样有整个 $\mu_{R-1}$ 轨道的根，各条所给轨道互不相交，由 G398a。若有零截断，取 $w=0$，此时也有限，故 $Z=0$ 另给一根。得 (399c)。这里只从最高极项得必要条件，没有把一个根反过来认作一条实际零线。

若 $\epsilon=1$，有 $j\le R+1$。若 $\epsilon=0$，有 $j\le R+2$。两种情形都给 $S_0\ge RT-2R$，合并 $S_0\le RK-1$ 得
$$
                          \boxed{\,T\le K+1\,} .              \tag{399d}
$$
$R=2$ 时两种情形统一为 $S_0\ge2T-4$。
