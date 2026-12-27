# 两族有理模型检验严格增量

## G2687a　放松哪一个条件

下面直接构造含极点的有理局部图，用于检验只取大参数盘和首项时的论证边界。它们满足常系数对数外积，且实际给出盘覆盖之间的映射。它们在若干有限位置有极点，不能用作多项式 Keller 对或 G468 的完整局部图。特别被下面例子排除的推理，是仅从所列大参数条件断言 $z=0$。

取正整数 $t\ge2,J,k$，$\gcd(k,t)=1$，置
$$
      D=Jk,\quad n=1+tD\ge5,\quad E=1+D,\quad R=1+k,\qquad
             H(u)=\int_0^u(v^t-1)^D\,dv .
$$
本组例子用 $k$ 表示差阶相关的整数，轴像的 $U$ 次数为 $d_*=t$，取 $p=1$。目标统一写为 $U,V=U^2+W/U$。

## G2687b　指定模型

令
$$
  X_s=Y^{Jt},\quad Z_s=Y^D u,\qquad
  \mathcal T=Y^{-1}(u^t-1),\qquad
          U=\mathcal T^{Jt},\quad W=\mathcal T^{-D}H(u).
$$
同时将 $Y$ 乘 $\zeta\in\mu_{Jt}$ 和 $u$ 乘 $\zeta^{-D}$ 时，$u^t$ 不变，$H(u)$ 乘 $\zeta^{-D}$，故两目标均为 $X_s,Z_s$ 的有理函数。直接得到
$$
   U=X_s^{-n}(Z_s^t-X_s^k)^{Jt},\qquad
          dU\wedge dV=-\frac{dX_s}{X_s}\wedge dZ_s .
$$
后式用 $dU\wedge dV=d\log U\wedge dW$。这里 $L_s=n,\ m_s=Jt^2$。
