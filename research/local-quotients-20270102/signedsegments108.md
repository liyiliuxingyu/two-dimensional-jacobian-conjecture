# 带符号的整数对

## G7289a　每次分裂的输入

取 G7288 中一处真分裂，写 $D$ 为单个盘内的质量和，不乘 $r$。记
$$
 \begin{gathered}
    E=-\alpha+Dd+\sum_{\rm out}N_j\nu(P-b_j),\qquad
    J=r\{D(d-1)-E\},\qquad \Gamma=\gcd(D,J),\\
    W=fr(d-1),\qquad H=frE=DW-fJ .
 \end{gathered}
$$
由于新尺度的高度是零，扩到分裂处的高度至少为 $N_i(d-\theta_i)>0$，故 $H>0$。盘外乘积按 G7252 给 $J$ 为整数，$W,H$ 也是整数，$\gcd(f,W)=1$。特别 $\Gamma\mid H$。在 $d\le1$ 时不采用 G7253 的多项式微分方程。

## G7289b　子段和虚设的零系数

不同非零轨道以 $i=1,\ldots,t$ 编号，单个根的质量为 $\mu_i$，零系数处为 $\mu_0$，没有零根时定为零。于是
$$
 \begin{aligned}
  D&=\mu_0+f\sum_i\mu_i,\qquad J_i=\mu_i W-H,\\
  J_0&=(\mu_0 W-H)/f=J-W\sum_i\mu_i,\qquad
  \Gamma_j=\gcd(\mu_j,J_j)\quad(0\le j\le t).
 \end{aligned}
$$
这些数在走到下一次真分裂或新尺度前保持不变，因为高度在这段上随尺度按对应质量线性变化。若 $\mu_0=0$，零项只为统一等式而形式加入，此时 $J_0=-H/f$，$\Gamma_0=H/f$，二者相加正好为零。
