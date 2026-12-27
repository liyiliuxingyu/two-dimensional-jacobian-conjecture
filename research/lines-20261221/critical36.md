# 全部临界值的首个变化阶

## G979a　无穷图内的总和

在 G976 的图内，取 $\mathcal U_v=0$ 的全部 $N-1$ 个 Puiseux 根 $v_i(s)$，按重数排列。因为全部根有限，记
$$
     \lambda_i=\operatorname{ord}_s
       \big(\mathcal U(s,v_i(s))-P(v_i(0))\big).
$$
求导得 $\mathcal U_s(s,v_i(s))$，由 (976) 此导数不恒零，其阶在零与 $e-1$ 之间。因此
$$
 \begin{gathered}
                 1\le\lambda_i\le e,\qquad
      \operatorname{ord}_s\mathcal V_v(s,v_i(s))=e-\lambda_i,\\
            \boxed{\qquad \sum_i\lambda_i=eN-D+1 .\qquad}     \tag{979}
 \end{gathered}
$$
末式用 (978)。在非共同临界点上必有 $\lambda_i=e$。互换坐标有同样结论，右侧换成 $eN'-D+1$。各个 $\lambda_i$ 暂时允许为非整数。

## G979b　小参数的强制公因子

若 $r=0$ 则 $D=pq(e+1)$，因此
$$
     g\ge \left\lceil(pq-1)\frac{e+1}{e-1}\right\rceil\ge pq .
$$
以 $q=2$ 为例，(892a) 给 $p=B-u-3$，$u=2,3$。约去公因子后，$P'$ 的剩余次数至多 $2u+5$，与 $B$ 和底值数目无关。对 $u=M=2$ 有
$$
          g\ge\left\lceil 2k-5-\frac{10}{k-2}\right\rceil,
          \qquad \sum_i\lambda_i=8k-1 .
$$
后式有 $2k+1$ 个加数。故至少有一项小于四。只用平均值时，不能推断必有一项恰好为一。
