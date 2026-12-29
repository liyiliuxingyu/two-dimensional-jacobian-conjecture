# 计算首面曲线上额外可开的幂

## G3041a　从旋转同余到节点整数

设 $s=v$，记
$$
   m_i=\mu_i/\lambda\ (i>0),\qquad
     b_*=\gcd_{i>0}|m_i-m_1|,\qquad t_i=u_0m_i-e .
$$
若各 $m_i$ 相同，取 $b_*=0$。则
$$
 \boxed{\qquad
       g=\gcd(b_*,|t_1|),\qquad
       h_\Psi=\gcd(b_*,r|t_1|)
              =g\gcd(b_*/g,r).\qquad}                          \tag{3041}
$$
第一式用 G3038 及 $\gcd(u_0,t_1)=1$。

对于第二式，按 G3016 至 G3017，把 $\Psi_N=z^j F_N(t)$ 除去 $z^j$ 后，$F_N$ 在 $0,\alpha_i$ 处的带符号零阶依次是 $-a,1$。因 $s=v$，别处无有限零极点。G2961 的同余消元可用 $N'=W/\lambda,\ C'=c_0/\lambda,\ b'=-a$。把消元所得两项 $C'+am_1,\ N'-jm_1$ 乘行列式一矩阵
$$
                       \begin{pmatrix} j&a\\ f&b\end{pmatrix}
$$
得到 $J_0/\lambda,\ L/\lambda-m_1$。因此
$$
              h_\Psi=\gcd(b_*,J_0/\lambda,L/\lambda-m_1).
$$
这同样容许 $L=0$，因 $t=0$ 的零阶已经按 G3017 计算。此时右侧为一。
