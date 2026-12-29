# 单后继接终式与接下一层

## G3030a　孤立的条件

在 G3029 的情形，如果唯一后继直接给终式，则 $R_1=((p+q)\mu-1)L_t/g_t>\mu$。于是不仅 $j>f+1$，还有
$$
      \mu\mid(f+1)L_t,\qquad
        \mu/\lambda\mid f+1,\qquad B_A=\lambda,\qquad d\ge2 .
$$
第一项乘回 $g_t$，再用 $\gcd(\mu,(p+q)\mu-1)=1$。第三项来自 G3026 及 $\Phi_1=\lambda$。因此此情形的亏格贡献严格为正。在 $d=1$ 的情形只能继续分裂，且必须有 $B_A<\lambda$。

## G3030b　多层同型节点

若从某个正状态起连续经过 $h$ 个 G3029 型节点，令其宽度分母依次为 $f_1,\ldots,f_h$。每一步都把重数 $M$ 和整数 $J$ 同时除以本步的 $f_i$。故
$$
   \prod_{i=1}^h f_i\mid\gcd(M,J),\qquad
   \frac{J_{\rm out}}{M_{\rm out}}=\frac JM .
$$
入圈局部次数 $J/\gcd(M,J)$ 沿这一串保持不变，设为 $d$。由 G3029，把这一串对 $\beta_c\gamma_c$ 和 $\beta_c N_c$ 的贡献分别相加得到
$$
    \frac{d-1}{2}\big(\Phi_{\rm in}-\Phi_{\rm out}\big),
         \qquad d\big(\Phi_{\rm in}-\Phi_{\rm out}\big).
$$
这是沿实际路径的条件描述，未给出连续实现这些节点的平面多项式。
