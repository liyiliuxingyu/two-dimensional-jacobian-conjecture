# 从消失阶取得多于次数估计的系数

## G7334a　带权导数的除法

假定 $\mathcal E_q$。固定 $kq\le j\le kq+k-2$。因 $h(\zeta x)=h(x)$，$\mathcal L_b(U(\zeta x))=\zeta(\mathcal L_b U)(\zeta x)$，故
$$
                  a_j-a_j^*=\mathcal L_{b_j}(U)
$$
对某个多项式 $U$ 成立。若 $U$ 在一个根的零阶 $e<q$，因 $b_j=2+(j-1)/k>q$，最低项系数不会被 $e-b_j$ 消去，不合右端被 $h^q$ 整除。于是 $U=h^q V$，得
$$
           h^{-q}(a_j-a_j^*)=\mathcal L_{b_j-q}(V).
$$
左边次数至多 $(k-2)D<R-1$。

## G7334b　只能为零的权

由 [G7318](../local-quotients-20270102/primitivedegree108.md)，若非零，则 $V$ 为首一形式幂 $h^{b_j-q}$ 的多项式部分乘常数。其导数像的权为
$$
                      (b_j-q)R-1\equiv jD\bmod d .
$$
但 $a_j-a_j^*$ 在权 $jD$ 上的每个系数均为零。乘除不变的 $h^q$ 不会改变此事实。故差为零。再以 G7330 的三角关系逐个恢复幂和，得到
$$
         \boxed{\quad \mathcal E_q\ \Longrightarrow\
                p_j=p_j^*\quad(1\le j\le kq+k-2).\quad}
$$
这是全局的多项式恒等，不仅是模掉 $h^q$ 后相等。$q$ 不必小于 $v$，分母上的次数限制在此处尚未用到。
