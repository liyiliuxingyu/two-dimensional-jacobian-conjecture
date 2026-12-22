# 每次降二阶的方程

## G999a　第二阶算子

置 $t=W^{-2},\ s=W^k\sum_{d\ge0}s_d t^d,\ s_0=1$。将 (998) 乘 $s$，在 $W^v$ 上的三个乘子是
$$
 \begin{aligned}
 D_2(v)&=v(v-1)+2/m+2(v-3/p)j,\\
 D_1(v)&=2v(v-1)x+2(v-1/p)y-2mz/p,\\
 D_0(v)&=v(v-1)x^2 .
 \end{aligned}
$$
由 $D_2(k)=0$ 得 $j=-p(mk(k-1)+2)/(2m(pk-3))$。同 G989，$D_2(k-2d)=4d(d-d_*)$。由 $s g=O(W^{-k})$ 对 $v=k-2d,\ 1\le d\le k$ 有
$$
             s_d=-\frac{D_1(v+2)s_{d-1}+D_0(v+4)s_{d-2}}{D_2(v)} .
$$
负指标给零。这一步已唯一决定 $P$。

## G999b　五个残差

令 $u=W\nu,\ \Phi_0=1+xt,\ h_0=1/m-\Phi_0u$。则 $u_0=k$，$u_d=-2d s_d-\sum_{i=1}^{d-1}u_i s_{d-i}$。记 $T_d=[t^d](Y/W^4)$，置
$$
 \begin{aligned}
  L_d&=4-2d-2(m-1)k,\\
  R_d&=2mp[t^d]h_0^3-6m z[t^{d-1}]h_0
                         +2(m-1)\sum_{i=1}^d u_i T_{d-i}.
 \end{aligned}
$$
$T_0,T_1,T_2$ 依次取 $R_d/L_d$。对 $3\le d\le7$ 则有
$$
    T_d=[t^d](p\Phi_0^3 u^2-4\Phi_0(j+yt)u),\qquad L_dT_d-R_d=0 .
$$
确实 (998a) 的误差除以 $W^3$ 后为 $O(t^8)$，两行中 $g$ 的贡献在相应归一化后均为 $O(t^{k+1})$，即使 $m=2$ 也够用。
