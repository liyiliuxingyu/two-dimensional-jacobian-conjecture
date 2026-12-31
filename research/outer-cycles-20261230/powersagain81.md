# 缺少外侧解时的首根筛选

## G5127a　逐个取前 $N-1$ 个幂和

若某个分量没有外侧解，则用 G5126 补齐或略去中心。首根多重集 $J$ 不能空，否则该分量只有有界解，$w$ 在完备正规化上必为常数。由 [G5071](../ramification-traces-20261230/boundedroots80.md)，此常数 $\alpha$ 满足 $A(\alpha)\ne0$，直线 $w=\alpha$ 上 $V$ 的次数二不能支配 $V^\circ$ 的次数 $4N$。

对 $1\le k<N$，有界解的幂和对扰动仍是 $O(b^{3-20s})$，不需要把它再乘以 $T^k$。由 G5125，总迹为
$$
          Q_k(T)+O(b^{4k-20z-5}),\qquad
           [T^k]Q_k=\sum_J\alpha^k,\quad\deg_T Q_k\le k.
$$

## G5127b　稀疏性同时传给余下因子

因 $N-1\le3z$，误差至多 $O(b^{-8z-5})$。[G5080](../ramification-traces-20261230/slotsquadratic80.md) 用 $b^{-i},0\le i<4$ 在 $\mathbb C((w_0^{-1}))$ 上分解，推出只有 $k=s$ 可有非零首幂和。因此
$$
                   \prod_{\alpha\in J}(1-\alpha x)
                         \equiv 1+c_Jx^s\bmod x^N .
$$
由 [G5063](../ramification-traces-20261230/primitiveeven80.md)，全部首根的倒序多项式只有 $s$ 的倍数和 $4s-\mu\ge N$ 这几种指数。互补因子故也有上述形式。若非空且非全部，至少一因子次数不超过 $N$，整个因子将只含 $s$ 的倍数幂。[G5081](../ramification-traces-20261230/allmiddle80.md) 的单位根旋转排除这种因子。于是全部同尺度普通解都在原分量中。
