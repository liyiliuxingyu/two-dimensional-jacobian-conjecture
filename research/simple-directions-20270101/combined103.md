# 辅助函数同时满足两侧极点界时

## G6915a　从整数次数取得两条约束

在 G6913 的条件下再假定 $d_F\le m/v$，则
$$
 \begin{aligned}
 u(H+2B)&\le2(uB-1)\lfloor m/v\rfloor+m+a_F,\\
     uv(H+2B)&\le 2m(uB+v-1).
 \end{aligned}
$$
后一式放宽了向下取整并用了 $a_F\le m$。若两侧都存在这样的辅助函数，应分别代入 $(u,v)=(p,q)$ 和 $(q,p)$。不去掉取整时，两条约束不能只保留一侧。

## G6915b　不用外端细账的界

若两侧都满足假设，记 $l=\min(p,q),\ h=\max(p,q)$。因 $B>1$，$lB+h-1<hB+l-1$，所以
$$
          \boxed{\quad
                 m\ge\frac{pq(H_0+2B)}{2(lB+h-1)}
                    \ge \frac{pq A}{2(lB+h-1)} .\quad}
$$
只要一侧确知 $a_F<m$ 或 $m/v$ 非整数，其对应第二行约束就是严格的。此处的 $l,h$ 与边方程解的次数和截断重合数无关。
