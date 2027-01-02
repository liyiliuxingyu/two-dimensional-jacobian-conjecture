# 在首面方程上独立读取两端的运动

## G6259a　每个零极位置的两个整数

只用 G6250 的真节点。对 $R$ 的每个零或极位置 $t_r$ 记
$$
         q_r=\operatorname{ord}_{t_r}R,\qquad
         a_r=\operatorname{ord}_{t_r}\!
             \left(t^{c_0/b}\prod_i(t-\alpha_i)^{\mu_i/b}\right).
$$
从 $0,\alpha_i$ 以及其余零点依次取数对
$$
       (f_r,u_r)=(f,L/b),\quad(1,\mu_i/b),\quad(1,0).
$$
$L=0$ 时仍用第一对。则
$$
          f_r q_r=e-nu_r,\qquad f_r a_r\equiv u_r\pmod{ez}.
$$
前式由 G6251 的阶数。后式在零处用 [G3012](../local-fibres-20261227/nodecurve56.md) 的 $L=f c_0+b' W_0$，其中 $b'$ 是局部 Bézout 系数，其他点直接成立。

## G6259b　用局部幂映射读闭路

在 $w$ 的小模或大模圈，令 $x_0$ 负转 $k_0$ 周，$y_0$ 正转 $l_0$ 周。$w$ 的绕数为 $e l_0+n k_0$。当它等于 $q_r d_0$ 时，$t$ 返回并在 $t_r$ 处正绕 $d_0$ 周，允许负数。由 G6250，$\zeta$ 在移动坐标中乘
$$
             \exp(-2\pi\mathrm i\,a_r d_0/(ez)).
$$
而 $\varepsilon$ 乘 $\exp(2\pi\mathrm i\, k_0/(ez))$。故在固定初始坐标中返回的条件是 $a_r d_0+k_0\equiv0\bmod ez$。比较根时必须扣除第二个角度。
