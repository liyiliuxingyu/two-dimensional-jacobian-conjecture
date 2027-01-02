# 一次判别式给出新的四个生成元

## G3881a　仍不假设有限变换

取 G3824 的 $b=1$。原先按 G3814 归一化的 $h$ 保持不变。另置 $W=h-c_*$，把方程写成
$$
 \begin{aligned}
      z^2&=WV+P(W), & P(W)&=\zeta^2+W P_1(W),\\
      Q&=(z+\zeta)/W, & \beta&=2\zeta ,\\
      N_1&=WQ, & f&=WQ^2-\beta Q=V+P_1(W).
 \end{aligned}
$$
选 $\zeta$ 为短截面上 $z$ 的值。记 $M=2a+1$。收缩分量在 $V=c$ 的重数为 $k_c$，这里指 $W$ 沿该分量的阶。令
$$
 D(T)=\prod_c(T-c-P_1(0))^{l_c},\qquad
 l_c=\begin{cases}k_c&\zeta\ne0,\\
               \lfloor k_c/2\rfloor&\zeta=0.\end{cases}
$$
G3823 给出 $\deg D=a$。取第四个函数 $S_1=Q D(f)$。

## G3881b　在仿射面上检查极点

$W,N_1,f$ 都在 $Z$ 上正则。若 $\zeta\ne0$，另一水平截面上 $z=-\zeta$，故 $Q=f/(z-\zeta)$ 在那里无极点。收缩分量上 $Q$ 极阶至多 $k_c$。若 $\zeta=0$，由 $Q^2=f/W$，极阶至多 $\lfloor k_c/2\rfloor$。这时没有其他水平零点。两种情形中 $f-c-P_1(0)$ 沿该收缩分量至少一阶零，故 $S_1$ 在所有余维一处正则，由正规性在 $Z$ 正则。
