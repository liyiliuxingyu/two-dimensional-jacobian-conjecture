# 两组总重数不能同时偏小

## G3246a　从整数接触阶恢复权差

令
$$
  k_P=\sum_{\mathcal P} k_\lambda,\quad
  k_Q=\sum_{\mathcal Q} k_\lambda,\quad
  m_P=\sum_{\mathcal P} r_\lambda,\quad
  m_Q=\sum_{\mathcal Q} r_\lambda .
$$
由 G3245，
$$
         m_P=(1-a/u)k_P,\quad m_Q=(1-b/v)k_Q,\quad
                             m_P+m_Q=n .
$$
各 $L_\lambda$ 对应的分量互不重叠，故 $l\ge k_Pd,\ l\ge k_Qd$。由于 $x=l(1-a/u-b/v)$，
$$
 \begin{aligned}
      x&=\frac{l}{n}
           \left(\frac{m_P(n-k_P)}{k_P}
                     +\frac{m_Q(n-k_Q)}{k_Q}\right)\\
       &\ge d\min(n-k_P,n-k_Q) .
 \end{aligned}                                               \tag{3246}
$$

## G3246b　都小于总次数时

若 $k_P,k_Q<n$，则 $x\ge d$。若 $i>0$，还因 $\theta$ 对两个高权式各占去 $i$ 重而有 $x\ge i d$。所以两种情况下都满足
$$
                             \Delta\ge d+\tau .
$$
对于 $i=0$ 直接由 (3244) 得到。对于 $i>0$ 用 $\Delta=x+(2-i)\tau$，再用 $d\ge\tau$。

若 $z=3$，则 $K\ge d+c_*$，代入 $2K+\Delta+2\le3d+c_*$ 矛盾。若 $z=2$，则 $K\ge c_*$，代入 $2K+\Delta+2\le2d+c_*$ 得 $K\le d-\tau-2<h$，违反 G3245b。因此至少一个总重数为 $n$。
