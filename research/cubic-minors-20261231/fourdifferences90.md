# 取两个不同的首相位

## G5831a　三次方程的两批根

记 $n=N-1$，故 $n$ 为奇数。取参数 $r$ 趋向无穷。给定三次单位根 $\lambda$，取首项为 $\lambda r$ 的 $u_\lambda,w_\lambda$，分别满足
$$
         u_\lambda^3-3a u_\lambda=r^3-b,\qquad
         w_\lambda^3-3a w_\lambda=r^3+b .
$$
这样的根由除以 $r^3$ 后的三个不同单根提升得到。故 $T(u_\lambda)=r^3$，$T(-w_\lambda)=-r^3$。两式相减直接给
$$
          \Delta_\lambda=w_\lambda-u_\lambda
                     \sim \frac{2b}{3}\lambda r^{-2}.
$$
这里用 $\lambda^{-2}=\lambda$。不需要知道 $a$ 造成的同阶以前的共同修正。

## G5831b　四个差的恒等式

由 G5830，
$$
   Y(u_\lambda)-Y(-w_\mu)=c_* M_{\lambda\mu},\qquad
    M_{\lambda\mu}=(u_\lambda+w_\mu)(u_\lambda-w_\mu)^n .
$$
因此取任意不同的 $\lambda,\mu$ 必有
$$
         M_{\lambda\mu}+M_{\mu\lambda}
                   =M_{\lambda\lambda}+M_{\mu\mu}.
$$
右边的每一项均为 $O(r^{1-2n})$。左边两个大项在把 $w$ 换为 $u$ 时确实相消，下节保留不能同时省略的首次变化。
