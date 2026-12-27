# 再下降两次得到的原函数

## G932a　不在临界截面上取导数

在固定 $Y=U^{1/2}$ 下展开，选
$$
           v=Q-h=(Y^2-G)^{1/2}/s,\qquad v\sim Y/s .
$$
此处 $W$ 为一般点，$Y$ 在无穷点作形式展开。令 $r_i=[Y^{p-i}]V$，则
$$
 \begin{aligned}
   r_0&=R/s^p,\qquad
   r_2=H/s^p,\\
   H&=P\left(E+(p-1)h D+\binom p2 h^2R\right)-\frac p2 G R .
 \end{aligned}                                                 \tag{932}
$$
特别 $H$ 在零点极阶至多 $m$，在非零有限处只有 $P$ 根上可能有单极点。后者使用 $P$ 在那里只有单零。

## G932b　雅可比方程的同一次项

在固定 $Y$ 下，由 (930)
$$
    \left.\frac{\partial V}{\partial W}\right|_Y
          =-\frac{\kappa W^{-m-1}}{2Pv}
                                  \big((h+v)^2-a^2\big)^m .
$$
括号的 $v^{2m-2}$ 系数为 $m(p h^2-a^2)$。最高的 $v^{2m}$ 项除以 $v$ 后，改用 $Y$ 还要计入 $-pG/2$。故
$$
 \begin{aligned}
      r_2'&=r_0'\,S ,\\
      S&=mP(p h^2-a^2)-\frac p2 G\\
       &=\frac p2\big((p+2)P h^2-C\big)-m a^2P .
 \end{aligned}                                                 \tag{932a}
$$
这个等式只比较 $Y^{p-2}$ 项，不需要先求 $r_1$ 的原函数。对 $m=2$ 读的是一次项，仍成立。
