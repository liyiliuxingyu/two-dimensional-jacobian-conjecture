# 各中心的常数也参与乘法

## G3109a　进位时多出一个算子

记 $\mathbf z=(z_i)_{i\in I}$，向量间用逐点乘法。对 $e,f\ge1,\ e+f<m+W$，有
$$
 \begin{aligned}
       \Gamma_e\Gamma_f&\subset\Gamma_{e+f},\\
     k_e+k_f=k_{e+f}+1\quad&\Longrightarrow\quad
       \mathbf z\,\Gamma_e\Gamma_f\subset\Gamma_{e+f}.
 \end{aligned}
$$
取任意向量 $a\in\Gamma_e,\ b'\in\Gamma_f$。在一般 $C_z$ 上相乘 (3108) 中的两件函数。令 $\Delta=k_e+k_f-k_{e+f}\in\{0,1\}$。因 $a_e+a_f=a_{e+f}+m\Delta$，把乘积的最高允许极阶系数按 (3108) 除回去，得到
$$
             \big((z-z_i)^\Delta a_i b'_i\big)_{i\in I}
                                  \in \Gamma_{e+f}.
$$
所有空间定义在固定平面上，和选定的一般值 $z$ 无关。当 $\Delta=1$ 时取两个不同的一般值相减，先得 $ab'$，再得 $\mathbf z ab'$。这个论证不要求各坐标都非零。

## G3109b　多个因子的版本

若 $e_1+\cdots+e_l=e<m+W$，置 $a=\sum_j k_{e_j}-k_e$。重复同一个曲线上首项的计算，用 $a+1$ 个不同的一般值插值，得
$$
       \mathbf z^j\Gamma_{e_1}\cdots\Gamma_{e_l}\subset \Gamma_e
                             \quad(0\le j\le a) .
$$
这里 $\mathbf z^0$ 指全一向量。插值使用特征零的二项式系数非零。例如 $d=2$ 时，G3090 的一次系数向量 $\mathbf a$ 处处非零，$2h=q+1$ 给出 $\mathbf a^2,\ \mathbf z\mathbf a^2,\ (\theta_i a_i^2)_i\in\Gamma_2$。故若 $\dim\Gamma_2=1$，则所有 $z_i$ 相同且所有 $\theta_i$ 相同。
