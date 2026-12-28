# 单后继而任意 $s$ 的曲线方程

## G3031a　统一参数

现只要求 $L=0,\ v=1$，故 $f\ge2$，$s\ge1$。写
$$
  n=1+fs,\quad W=fq_0,\quad J=fsq_0,\quad
              j\mu=nq_0,\qquad J_1=(n-f)q_0 .
$$
其中 $\mu=\mu_1$，$q_0$ 与顶点次数参数 $q$ 无关。令 $\lambda'=\gcd(\mu,q_0)$，$h=\mu/\lambda',\ d=q_0/\lambda'$。则
$$
         h\mid n,\quad d\mid j,\quad
           \gcd(h,fs)=\gcd(d,f)=\gcd(h,d)=1 .
$$
从而 $\lambda=\lambda',\ \Phi=f\lambda,\ \Phi_1=\lambda,\ e_N=f$。由 G3013，
$$
              g_N=(f-1)(d-1)/2,\qquad \deg\Psi_N=d(n-f).
$$

## G3031b　直接换元

常数伸缩后，设 $t=\xi^j\eta^f$，非零根轨道参数为一，固定的部分满足
$$
                      \xi^d=c(1-t)^h,\qquad c\ne0.
$$
这是因为 (3012) 内公共底正比于 $\xi^{-q_0}(t-1)^\mu$。取 $a_1^d=c$，由 $\gcd(d,h)=1$ 有本函数域内的 $Y_1$ 使
$$
             \xi=a_1Y_1^{-h},\qquad 1-t=Y_1^{-d}.
$$
具体地对 $\xi/a_1$ 和 $1-t$ 用 $h,d$ 的 Bézout 系数相乘即可。再取 $a_1^j a_2^f=1$，令 $X_1=\eta/(a_2Y_1^{sd})$。由 $hj=nd$，双向给出
$$
              \boxed{\quad Y_1^d=1+X_1^f,\quad
          t=\frac{X_1^f}{1+X_1^f},\quad
               \eta=a_2 X_1(1+X_1^f)^s .\quad}                \tag{3031}
$$
这些变量只在当前极限曲面上使用。
