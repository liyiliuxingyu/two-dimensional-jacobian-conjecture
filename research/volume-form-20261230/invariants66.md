# 不变正则函数的首系数范围

## G3965a　在三处计算阶

设 $F$ 是 $Z$ 上非恒定的对合不变正则函数，$n=\deg_y F$，$L_F(t)=[y^n]F$。由不变性和 G3961，
$$
               P_F=A^n L_F(T_1)\in\mathbb C[\xi],\quad
                                  \deg P_F\le n .
$$
在无穷处 $A$ 的极阶为 $m_0+\ell+1$。于是
$$
         (m_0+\ell)n\le \ell\operatorname{ord}_\beta L_F
                                \le (m_0+\ell+1)n .            \tag{3965}
$$
若 $a=0$，在零点有 $\ell\deg L_F\le(m_0+\ell+1)n$。若 $a\ne0$，由 $A=rP_H/T_1'$，得
$$
        \deg L_F\le(v_0+2)n,\qquad
            \ell\operatorname{ord}_\gamma L_F
                                    \ge(\ell-1-u)n .
$$
第一式来自 $\xi^\ell=a$ 的每个根，第二式来自零点。$A$ 在零点的极阶 $\ell-1-u$ 为正。

## G3965b　所有其余零点的总数

若 $a=0$，$\beta$ 以外的零点总重数至多 $n/\ell$。若 $a\ne0$，因 $m_0=u+\ell v_0$，扣去 $\beta,\gamma$ 的强制下界后，同一上界 $n/\ell$ 仍成立。也可直接在 $\xi$ 线上计数。每个其他根都有 $\ell$ 个互异的原像，且 $A$ 在那里无零极。

这对 G3936 各图的三个坐标都成立。高次原目标 $U$ 未知不变性，不能直接代入。
