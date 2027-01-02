# 一个完整的消失判据

## G6935a　单个同余类的平均

对 $1<r\mid N$，用 $D_r=\{0,N/r,\ldots,(r-1)N/r\}$。沿用 G6930 的 $b_k$。不必假定 $D_r$ 是区组，
$$
           \frac1r\sum_{i\in D_r}y_i
                          =b_0+\sum_{k<0,\ r\mid k} b_k z^k .
$$
因 $r>1$，首次项 $b_1z$ 被消去。故所有这些负系数为零，等价于 $D_r$ 的示性向量属于 G6932 的 $R$。示性向量的全循环平移张成 $V_{N/r}$，且 $R$ 不变。由 G6934 得
$$
   \boxed{\quad
      b_{-jr}=0\quad(j=1,2,\ldots)
          \quad\Longleftrightarrow\quad
         \exists\,s\in\mathcal T,\quad s\mid r .\quad}
$$

## G6935b　伴随的完整检验

若存在 $G$，写 $G(x,y(z))=\sum_{k\le M} v_k z^k$。依 G6933，同一判据等价于
$$
        v_k=0\qquad
              (r\mid k,\ k\notin N\mathbb Z_{\ge0}) .
$$
必要方向由区组的多项式迹得出。充分方向是平均式只含 $t$ 的非负整数次，故属于 $\mathbb C[t]$，这里还要确认系数。对所有 $k\in N\mathbb Z_{\ge0}$，$v_k$ 本来就是全部 $N$ 个共轭的平均中相应的系数，由 G6929b 取 $r=N$ 即为复常数。这样补足了系数域步骤。
