# 三个正次数共线时的严格矛盾

## G3363a　先算共同次数

在第二类 (3360a) 中，$h,k,n$ 在中央方向上共线。因 $(p,q)=g(d,e)$，三数
$$
        \deg B+h\deg w,\qquad\deg C+k\deg w,\qquad
        \deg D+n\deg w
$$
作为 $h,k,n$ 的函数仿射。由 G3362b 至少两个最大，故三者全相等。特别
$$
      (k-h)\deg w=p(B_P-C_P)+q(B_Q-C_Q).
$$
令 $t_{hk,i}=(B_i-C_i)/(k-h)$，$t_{0h,i}=(a_i-B_i)/h$，其中 $i=P,Q$。于是 $\deg w=p t_{hk,P}+q t_{hk,Q}$。

## G3363b　两条极限链的斜率

由 $P$ 轴的次数链 $0,h,k,n$，有 $t_{0h,P}\ge t_{hk,P}$，允许合并。$Q$ 轴的次数链是 $0,h,n$，故 $t_{0h,Q}\ge t_{hn,Q}$，其中 $t_{hn,Q}=(B_Q-D_Q)/(n-h)$。点 $k$ 在 $h,n$ 的弦下，且严格低于弦。为核对严格性，$h,k,n$ 三个指数点不共线，投影中共线的方向由一个非零齐次线性式给出，已知其零线经过 $(d,e)$。$Q$ 轴方向 $(0,-1)$ 不在此线上。故 $C_Q+k t_{hn,Q}>B_Q+h t_{hn,Q}$，即 $t_{hn,Q}>t_{hk,Q}$。

结合 (3362)，
$$
 \begin{aligned}
     \deg(A_0+A_1)&\ge p a_P+q a_Q\\
       &=\deg B+h(p t_{0h,P}+q t_{0h,Q})\\
       &>\deg B+h\deg w .
 \end{aligned}
$$
这违反 (3357) 和 G3363a。因此第二类全部排除。没有假定每个折点都被实际取到，也没有对共同方向处的端点首项作不抵消假设。
