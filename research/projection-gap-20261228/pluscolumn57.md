# 正行列式迫使共同根在零点

## G3118a　包络的因子

先设 (3117) 中 $\sigma=1$，则
$$
                \pi=g^B/f^D,\qquad \chi=g^a/f^c .
$$
任一 $f$ 独有根使 $\chi$ 有极点。由 G3116b 只有一根 $\theta$ 属于这种情形，它也必须使 $\pi$ 有极点，故 $D>0$。无穷处两式没有极点，$B>0$ 由行列式得到。因此
$$
            \frac ca>\frac DB\ge\frac{n+1}n .
$$
非零共同根使两式均有极点，故只能有零为共同根。记 $k$ 为 $f$ 在零的重数，有
$$
       f=l w^k(w-\theta)^{n-k},\quad 1\le k<n,\quad
       g(0)=h(0)=0,\qquad c\le a(k+1)/k .                    \tag{3118}
$$
最后一式来自 $\chi$ 在零无极点。$h'=-f$ 说明 $h$ 在零的重数为 $k+1$，其他根均简单，因为 $h(\theta)=g(\theta)\ne0$。

## G3118b　分母的精确极阶

沿 $Q=0$ 的任一分量，$w$ 必有极点，否则 $-D<-B$ 不可能。设 $\nu(w)=-s<0$，比较
$$
               h(w)+Xw=Y,\qquad (n+1)s,\ B+s,\ D .
$$
若 $s>D/(n+1)$，第一项严格最大。若 $s<D/(n+1)$，第三项严格最大。故
$$
       \delta=D/(n+1)\in\mathbb Z_{>0},\quad
            s=\delta,\quad \nu(\gamma)=-n\delta,\quad
                     \rho=n\delta-B\ge0 .
$$
$\gamma$ 的阶由 G3115b 得到。于是 $T=Q^\delta w,\ A=Q^{n\delta}\gamma$ 都是多项式，且无 $Q$ 的因子。
