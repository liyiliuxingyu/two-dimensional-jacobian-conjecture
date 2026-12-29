# 正负三分之一参数的相位差

## G3155a　变换为无一阶导数的方程

在 $0\le x<\pi/2$ 上设
$$
       f_\nu(x)=(\cos x)^\nu P_l^\nu(\sin x),\qquad
       k_\nu=l+\nu,\qquad \nu=\pm\sigma .
$$
$P_l^\nu(\sin x)$ 的方程的一阶导数系数为 $-2\nu\tan x$。乘上所给幂次后，
$$
      f_\nu''+(k_\nu^2+\nu(1-\nu)\sec^2 x)f_\nu=0 .
$$
偶数 $l$ 使两个初值都满足 $f_\nu'(0)=0$，$f_\nu(0)\ne0$。各自除以初值后，取连续相位 $\theta_\nu(0)=0$，使向量
$$
           (f_\nu,-f_\nu'/k_\nu)/f_\nu(0)
              =r_\nu(\cos\theta_\nu,\sin\theta_\nu),
                     \qquad r_\nu>0 .
$$
解的唯一性保证此向量从不为零。对两坐标作外积再除以长度平方，得
$$
  \theta_\nu'=k_\nu+
            \frac{\nu(1-\nu)}{k_\nu}\sec^2x\cos^2\theta_\nu .
                                                               \tag{3155}
$$
该公式在函数零点处同样有效。

## G3155b　只在正参数的根处比较

取 (3154a) 的 $\phi$，置 $D_*=\theta_\sigma(\phi)-\theta_{-\sigma}(\phi)$。积分 (3155) 给
$$
  \frac{2\phi}{3}\le D_*
   \le \frac{2\phi}{3}
       +\left(\frac{2/9}{l+1/3}+\frac{4/9}{l-1/3}\right)\tan\phi
   <\frac{\pi}{3}+\frac{16}{11\pi}<\frac{\pi}{2} .
$$
倒数第二步使用 $l\ge4$ 和 $l/(l-1/3)\le12/11$，最后一步用 $\pi>3$。因为 $\theta_\sigma(\phi)$ 模 $\pi$ 为 $\pi/2$，可知 $P_l^{-\sigma}(t)\ne0$ 且 $\tan\theta_{-\sigma}(\phi)=\cot D_*>0$。尤其 (3153) 中 $b\ne0$。

由 (3154) 第二式和负参数的对数导数，写成
$$
     \frac a b=t+\cos\phi\,J,\qquad
       J=\frac{(l-1/3)\cot D_*+\tfrac13\tan\phi}{l-2/3}>0 .
                                                               \tag{3155a}
$$
这里分母中的 $l-2/3$ 与相位用的 $l-1/3$ 必须区分。
