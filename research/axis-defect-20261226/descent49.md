# 长支能否下降到两个坐标

## G2085a　把负幂集中在一个比值

在 $U=u^2+v^l$ 下作奇偶分解。由 G2083b 中的权界，令 $p=\lfloor l/2\rfloor+1$，可写成
$$
 \begin{aligned}
       V={}&U^2 C_0+U v^p C_1+v^{l+p} C_2\\
           &+u(U B_1+v^l B_2),\qquad B_1(0)=2,\quad B_2(0)=1 ,
 \end{aligned}
$$
其中未知函数均解析于 $(U,v)$。偶部的 $U^0,U^1$ 项须严格超过权 $3l$，所以得到指数 $l+p,p$。奇部主项为 $u(2U+v^l)$。

在长支上置
$$
           X=u/t^g,\qquad Y_0=v^l/t^{2g},\qquad a=v^p/t^g .
$$
最后一个比值有正阶，因 $2p>l$。方程为
$$
 \begin{aligned}
      X^2+Y_0&=1,\\
      t^g C_0+a(C_1+Y_0 C_2)+X(B_1+Y_0 B_2)&=Y(t)/t^{3g}.
 \end{aligned}                                                 \tag{2085}
$$
系数中已代 $U=t^{2g}$。先把 $a$ 当作独立变量。在 $(v,t,a)=0$ 处，$(X,Y_0)=(-2,-3)$ 为简单解，故得到两个解析函数 $X(v,t,a),Y_0(v,t,a)$。

## G2085b　一次 Weierstrass 除法

还必须使用
$$
                     a^2=v^{2p-l}Y_0(v,t,a) .
$$
左减右在 $(v,t)=(0,0)$ 时恰为 $a^2$。将 $X$ 对这个方程作 Weierstrass 除法，余式形如 $X_0(v,t)+a X_1(v,t)$，$X_0(0,0)=-2$。沿每一条长支乘回 $t^g$ 后得到同一个解析函数
$$
              \boxed{\quad u=u_*(v,t)=t^g X_0(v,t)+v^p X_1(v,t).\quad}
                                                               \tag{2085a}
$$
这一步同时适用于全部长支。仅由 $u$ 的首项等于 $-2t^g$，不能推出它在 $(v,t)$ 中解析。
