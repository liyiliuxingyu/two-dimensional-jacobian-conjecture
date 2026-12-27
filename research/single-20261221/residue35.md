# 整个目标代数上的留数条件

## G871a　一个线性泛函

独立固定 (865) 的 $k,g$，在 $\mathbb C(X,w)$ 内写
$$
     \mathcal R=\mathbb C[X,w]\cap\mathbb C[T,f],\qquad
     \Omega=w^{k-2}dX\wedge dw=Z^{k-2}dT\wedge df .
$$
设 $H\in\mathcal R$。定义
$$
 \begin{aligned}
      I_H(X,w)&=\int_0^w H(X,v)v^{k-2}\,dv ,\\
       \Lambda(H)&=\operatorname{Res}_{X=0}
             I_H\big(X,-g(X)/X^k\big)\,dX .
 \end{aligned}                                               \tag{871}
$$
这里积分只指多项式原函数在两端的差。若有 G867 的解，则
$$
           \boxed{\qquad \Lambda(\mathbb C[U_0,V_0])=0 .\qquad}    \tag{871a}
$$
事实上对 $H=F(U_0,V_0)$，取 $P_u(u,v)=F(u,v)/c$，则 $\alpha=P(U_0,V_0)dV_0$ 在两张图上都是多项式一形式，且 $d\alpha=H\Omega$。于是 $\alpha+I_H\,dX$ 是 $X,w$ 图上的闭多项式一形式。将其原函数限制到 $T=0$，又因 $\alpha$ 在该线上是 $f$ 的多项式一形式，得到 (871a)。

## G871b　两个坐标中的有限公式

记 $H=\sum h_{ij}X^i w^j=\sum h'_{ab}T^a f^b$，则
$$
 \begin{aligned}
  \Lambda(H)&=\sum_{i,j}\frac{(-1)^{j+k-1}h_{ij}}{j+k-1}
             [X^{k(j+k-1)-i-1}]g^{j+k-1}\\
   &=\sum_{a,b} h'_{ab}(-1)^a
         \frac{a!(k-2)!}{(a+k-1)!}
                [f^{k+(k+1)a-b}]D^{a+k-1} .
 \end{aligned}                                               \tag{871b}
$$
负指数的系数一律为零。第二式在 $f=1/X$ 中以 $z=fv$ 代入积分，端点为 $0,D(f)$。因 $dX=-df/f^2$，而取的是 $X=0$ 不是 $f=0$ 的留数，两负号相抵。
