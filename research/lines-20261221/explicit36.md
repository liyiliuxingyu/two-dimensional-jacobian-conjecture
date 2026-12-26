# 第二次下降的显式系数

## G988a　三个乘子

写 $a_{i,d}=[t_0^d]a_i$，对 $b_i,C_*$ 类似记为 $b_{i,d},C_d$，负指标均为零。令 $z_i=Z X_i$。定义
$$
 \begin{aligned}
   L(v)&=A^2\big(v(v-1)/2-v/m+(2m+1)/m^2\big),\\
   T(v)&=L(v)+(v-6/p)j_3,\\
   W_i(v)&=A e_i v(v-1-1/m)+(v-2/p)y_i-2m z_i/p,\\
   H_i(v)&=e_i^2 v(v-1)/2 .
 \end{aligned}                                                 \tag{988}
$$
由 (986)–(987) 读出 $j_3=(1-L(2k))/(2k-6/p)$。对 $v=2k-2d,\ 1\le d\le k$ 有
$$
 \begin{aligned}
 b_{i,d}&=(-2-2d A)a_{i,d}+(v+2)e_i a_{i,d-1},\\
 C_d&=T(v)a_{i,d}+W_i(v+2)a_{i,d-1}+H_i(v+4)a_{i,d-2}.
 \end{aligned}                                                 \tag{988a}
$$
末行只取 $x$ 的正次项，因而不要求两个 $b_*$ 相同。第一行在 $d=k$ 时仍给 $B_i$ 的一次项。

## G988b　解出初值

令 $\alpha_i=a_{i,1}$。由 (985) 的一次项，$\alpha_i+b_{i,1}+C_1=2\ell_0$，故
$$
   e_i=\frac{(1+2A)\alpha_i-C_1+2\ell_0}{2k},\qquad
                    W_i(2k)=C_1-T(2k-2)\alpha_i .             \tag{988b}
$$
后式解出唯一的 $y_i$，因 $2k-2/p>0$。于是两端只剩 $\alpha_+,\alpha_-,C_1,\ell_0,X_+,X_-$，其中还有 $X_+ X_-=\ell_0^2$ 及 G985a 的单位根限制。
