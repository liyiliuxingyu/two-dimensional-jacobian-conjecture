# 引入五进赋值

## G1778a　两种伸缩可以共用的条件

仍用 G1755 的输入，现写 $c=5^e m,\ 5\nmid m,\ e\ge2$，$\nu(5)=1$。置
$$
          K=\nu\binom{2m}{m},\qquad K\le(5^e/2-2)e .          \tag{1778}
$$
设 $h>1$。因为 $5\nmid 2c-3$，约化后 $\eta$ 的阶仍为 $h$，特别 $1-\eta$ 为单位。按 G1756 的偏移证明与中央二项式的精确式可得
$$
   \nu(\mu_i)\ge-e\quad(1\le i<5^e),\qquad
   \nu(\mu_i)\ge-e-K\quad(i\ge1).
$$
当 $h\ne3$ 时，$c\mu_1=-c(1-\eta)^2+2(1+\eta+\eta^2)$ 是单位。取 $\lambda=-6/\mu_1$，有 $\nu(\lambda)=e$。置 $b_i=\lambda^i\mu_i/(2i+1)!$。则 $b_1=-1$。由 $\nu((2i+1)!)\le i/2$ 得
$$
          \nu(b_i)\ge(i-1)e-i/2\ge e-1
                                       \quad(2\le i<5^e).
$$
对 $i\ge5^e$，首个下界减去 $K$ 后仍至少为 $e-1$。

## G1778b　三阶时

若 $h=3$，由 G1766 的有理式，$\nu(\mu_1)=0,\ \nu(\mu_2)=-e$。取 $\lambda^2=120/\mu_2$，则 $b_2=1,\ \nu(\lambda)=(e+1)/2$，$\nu(b_1)=(e+1)/2$。当 $3\le i<5^e$ 时有
$$
                \nu(b_i)\ge(i/2-1)e .
$$
在 $i\ge5^e$ 时可减去 $K$，仍至少为 $e$。故在偶权上，含有两次奇下标或含有大于二的偶下标的贡献均消失模 $5^e$。
