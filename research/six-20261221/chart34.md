# 六次参数的二次与五次坐标

## G829a　只剩一个普通中心

回到 (819)。记 $m=(q-1)/2\ge1$，则
$$
                 q=2m+1,\qquad p=5m+2,\quad p-2q=m .
$$
$k=5$ 只有一个普通中心，(815a) 中 $l=-\beta\ne0$。可取 $l=c_1 c_2=1$。具体地，令 $\gamma^2=c_1c_2,\ t=(l/\gamma)t',\ y=\gamma^3 y'/l^2$，则 $w=\gamma(t'^2 y'+1/t')$，两中心各除以 $\gamma$。目标按 (814a) 重标度，略去撇号。记 $\sigma=c_1+c_2$，允许两个中心重合。于是
$$
          w=t^2 y+1/t,\quad D(w)=w^2-\sigma w+1,\quad
                            X=tD(w).
$$
固定 $y$ 展开 $t\to0$，
$$
        X=1/t-\sigma+t+2t^2 y+O(t^3),\qquad
             w=X+\sigma-1/X+O(X^{-2}).
$$
令
$$
             W=X^2(w-X-\sigma)+X,\qquad Q=1/X .
                                                               \tag{829}
$$
故 $w=WQ^2-Q+\sigma+1/Q$。当 $t\to0$ 时 $Q\to0$，$W\to\sigma-y$。反过来固定 $W$、$Q\to0$，由 $t=X/D(w),\ y=(w-1/t)/t^2$，仍有 $t\to0,\ y\to\sigma-W$。例如 $w-1/t=(\sigma-W)Q^2+O(Q^3)$。

## G829b　最高次系数

由 (814b) 代入后两目标是 $W,Q,Q^{-1}$ 的多项式，负幂由上一节排除。原单项式 $X^i w^j$ 对 $Q$ 的最高次数为 $2j-i$，由
$$
                       m(2j-i)+j=qj-mi
$$
和 (815)，$U$ 的上界是二，且等号只来自 $w$。$V$ 中 $i\ge0$ 时，若 $2j-i\ge5$，则 $j\ge3$，违反 (815)。故五次项仅来自 $D(w)/X$。两项系数分别为 $W,W^2$。
