# 真轴上两个导数有大量公共零点

## G4202a　精确计到重数

设 $C_i=\gcd(P_i',Q_i')$ 取首一。由 G4189、G4201，
$$
 \begin{aligned}
       \sum_i m_i\deg C_i
             &=a(qL-1)-q-1-s_1\\
             &\quad+\sum_{z\in Z_{\rm sm}}\min(\mu_V(z),\mu_U(z)).
 \end{aligned}
$$
若用 [G3852](../double-model-20261230/axisdegree65.md) 的 $aL=(2a+1)h+1$，以及 [G3824](../double-model-20261230/degreeone65.md) 的域次数 $N=q(2a+1)h$，右侧第一行正好为 $N-a-1-s_1$。在无重根时即为 $N-2a-1$。

## G4202b　余数还能给出逐点限制

在任一光滑点上，G4191 表明 $\mu_U\equiv\mu_V\bmod m_i$。若 $\mu_V<m_i$，则该点不能给分母贡献。更一般地，
$$
         B_i\ \le\
           \sum_{z\in R_i\cap Z_{\rm sm}}
                      \left\lfloor\frac{\mu_V(z)}{m_i}\right\rfloor .
$$
例如 $D_0$ 无单根且所有光滑临界点的 $\mu_V$ 为一时，每个 $B_i=0$。于是每条轴上 $Q_i'/P_i'$ 都是多项式，次数恰为 $(p-q)L$。这并不推出 $Q_i$ 是 $P_i$ 的多项式。后一个结论还须控制同一 $P_i$ 值上不同参数的函数值。
