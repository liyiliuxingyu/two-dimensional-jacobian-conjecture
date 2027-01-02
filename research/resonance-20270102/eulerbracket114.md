# 用欧拉导数消除负一次的记号

## G7729a　旧层截断

取
$$
           F=\sum_{0\le j<i}w^{u-j}F_j(p),\qquad
           G=\sum_{0\le j<i}w^{v-j}G_j(p),
$$
$F_0=A,G_0=D$。第 $j$ 层的 $p$ 指数均为正，模 $n$ 同余于 $1-3j$，上界分别为 $3u,3v$。本节中的 $F,G$ 只表示旧层，未含要求解的第 $i$ 层。

令 $X=w\partial_w,\ Y=p\partial_p$。这里只在微分算子中暂用 $X$，与第一坐标图的横坐标分开。写
$$
              [F,G]_E=(XF)(YG)-(YF)(XG).
$$

## G7729b　旧项右端

假定权降一到 $i-1$ 的雅可比条件已经全部满足。由 [G7728](inputsplit114.md) 的首式和两种导数的关系，有
$$
        [F,G]_E=\gamma w^Sp^2+w^{S-i}p\,J_{\rm old}(p)
                            +\sum_{h>i} w^{S-h}T_h(p).
$$
$J_{\rm old}$ 是 [G7713](../six-layers-20270102/auxseries113.md) 所用普通导数意义下旧层的贡献。加入第 $i$ 层 $U,V$ 后，必须要求 $\mathcal L_i(U,V)=-J_{\rm old}$。
