# 在后继图上也要读同一个参数

## G1008a　从大尺度到小尺度

对每个结点定义
$$
              H_\theta(Y)=\sum_{j\in\mathcal J,\ j<N\theta} c_j Y^j .
$$
以下证明
$$
 \begin{aligned}
      &N\theta\in\mathcal J,\qquad
                  N\mid j k_i\quad (j\in\mathcal J,\ j<N\theta),\\
      &AB-H_\theta(Y)=s^{e+\rho}
                 \big(K(0,0)L(z)/a+\text{正阶项}\big)
                      \quad\text{对某个 }Y^N=A .
 \end{aligned}                                                 \tag{1008}
$$
这里 $k_i$ 遍历本结点的各个子簇重数。首结点由 G1007 已证，包括整除性，因为扣除的 $F^{j/N}$ 都有理。形式和 [G777](../rotation-20261221/marks33.md) 类似，但现在截取的是严格小于临界指数的项。

## G1008b　选定一条边

假定 (1008) 对母结点已证，取其中 $k$ 重子簇的下一张分离图，$\delta=\rho'-\rho>0,\ a'=a+k\delta$。则
$$
          \theta'=\frac{e+\rho'}{a'}<\theta,\qquad
                    a'(\theta-\theta')=(k\theta-1)\delta .
$$
这里 $k\ge2,\theta>1$。以 $H=H_\theta$ 的不同旋转编号，令
$$
    \mathcal C=\mu_N/\{\zeta:H(\zeta Y)=H(Y)\},\qquad
       T=\sum_{\zeta\ne1}\frac{j_\zeta}{N},
$$
其中稳定子取在 $\mu_N$ 内，$j_\zeta$ 为 $H(\zeta Y)-H(Y)$ 的**最低**非零指数。$H=0$ 时 $\mathcal C$ 只有一元，和为零。
