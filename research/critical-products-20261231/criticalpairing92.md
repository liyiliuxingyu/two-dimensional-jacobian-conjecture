# 临界环上的一个非退化行

## G5977a　用原权读最高系数

取 $x,z,s$ 的权为 $1,\omega=m/q,m$，记
$$
          w=(q-2)\omega,\quad T=m-1+w,\qquad
              \lambda(f)=[x^{m-1}z^{q-2}]f
$$
其中先按 G5976 的基约化。首一消去 $z^{q-1}$ 时严格降权，消去 $x^m$ 时除 $-s$ 外严格降权。故若 $f$ 的权至多 $b$，则 $\lambda(f)$ 在 $s$ 上的次数至多 $\lfloor(b-T)/m\rfloor$。负上界表示零。这一步保留原权，不需要非常系数领先。

## G5977b　每个特殊纤维都可配对

固定 $s=\sigma$。若某个约化向量非零，取其最高权单项式 $x^i z^j$，系数为 $c$。基元的权两两不同，因为 $(q,m)=1$ 且 $z$ 次数差小于 $q$。乘上 $x^{m-1-i}z^{q-2-j}$ 后，所选项恰好给最高基元，其他项权严格更小，约化不能把它们抬高。故配对
$$
             (f,g)\longmapsto \lambda_\sigma(fg)
$$
非退化，$\lambda_\sigma$ 表示先约化后令 $s=\sigma$。即使特殊纤维含幂零元也成立。

对 $\alpha\in P$，令 $\xi_\alpha$ 是 $(t-\alpha)\Phi$ 在 $t=\alpha$ 的值。它是 $\mathcal B/(s-S(\alpha))$ 的非零元，故
$$
            r_\alpha(h)=\lambda_{S(\alpha)}(h\xi_\alpha),
                          \qquad h\in\mathbb C[x,z]
$$
是非零泛函。它等于有理函数 $\lambda(h\Phi)$ 在 $\alpha$ 的一次极部系数，因为乘法表对底变量为多项式。
