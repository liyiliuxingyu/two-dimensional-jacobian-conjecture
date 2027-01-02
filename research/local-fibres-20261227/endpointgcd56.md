# 把幂指数写成端点差的最大公因数

## G2962a　不依赖 Bézout 系数

由 G2920 的整幺模变换
$$
         A'/\lambda=R C_0'+a_0 N,\qquad L/\lambda=K C_0'+b_0 N .
$$
该矩阵将 $(b',j)$ 送到 $(1,1)$，因 $Rb_0-Ka_0=1$。所以 G2961b 就是
$$
          A'/\lambda\equiv L/\lambda\equiv M_i\pmod h
                     \qquad(1\le i\le v).
$$
特别
$$
 h_\Psi =
 \begin{cases}
       1,&s>v,\\
       \gcd(A'-\mu_1,L-\mu_1,\{\mu_i-\mu_1\}_i)/\lambda,&s=v .
 \end{cases}                                                   \tag{2962}
$$
约定最大公因数非负。$A'\ne L$ 使第二行是有限正整数。它与非零轨道次序无关。

## G2962b　零极阶的公因数可能给得过大

设 $\Psi$ 所有零极阶的最大公因数为 $h_{\rm div}$，则必有 $h_\Psi\mid h_{\rm div}$。反过来要求一个整除后的次数零除子仍是主除子，不能在一般曲线上预设。G2961 的做法只在球面上从各点的阶反推幂根，在 $C_*$ 上先保存循环特征。尤其计算 $h_\Psi$ 时无需猜出光滑模型的除子类群。
