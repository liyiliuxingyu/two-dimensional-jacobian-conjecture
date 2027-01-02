# 不重复开根的首面曲线

## G3730a　保留当前截断的原坐标

令 $U=\varepsilon^{-pW}$，$\varepsilon$ 很小且非零。设
$$
                  r=\varepsilon^f\xi,\qquad
                  w=\varepsilon^{-j}\eta,\qquad \xi\ne0 .
$$
在 $\xi\eta\ne0$ 的紧集上，$\varepsilon^{pW}U$ 的极限为
$$
          \left(C \xi^J\eta^M
                    \prod_i(1-\alpha_i/(\xi^j\eta^f))^{m_i}\right)^p .
$$
$C\ne0$，可吸收常数根。这个式子直接从 G3729 的两首式展开而来。按 $w$ 的多项式写出后同样适用于 $\eta=0$。系数关于 $\varepsilon$ 为收敛幂级数，因为原来关于 $t$ 有理，已移去有限极部。置极限等于一，得光滑曲线。加权方向 $(f\xi,-j\eta)$ 上的导数为 $-pW$。

## G3730b　整指数换元

取整数 $A,B'$ 满足 $jB'-fA=1$。在环面写
$$
    T=\xi^j\eta^f,\quad z=\xi^A\eta^{B'},\qquad
    \xi=T^{B'}z^{-f},\quad\eta=T^{-A}z^j .
$$
逆变换单值。令 $c_\infty=B'J-AM$，$c_z=c_\infty-\sum_i m_i$。首面方程为
$$
         (C z^W T^{c_z}\prod_i(T-\alpha_i)^{m_i})^p=1 .
$$
这里没有再把 $\xi$ 开 $f$ 次根。这样处理的好处在于后面得到的每个一般首面点只给一个当前坐标 $(r,w)$，无需最后猜测要除以几。
