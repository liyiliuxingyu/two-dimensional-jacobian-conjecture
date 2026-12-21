# 交比参数和共轭

## G916a　把两个点放在零和一

利用 G915 的仿射不变性取根为 $0,1,\lambda$，$\lambda\ne0,1$。在无穷展开第一式，去掉共同符号 $(-1)^{n+1}$，得到
$$
       g(\lambda)=0,\qquad
       g(X)=\sum_{j=0}^{n+1}
                    \binom{\nu}j\binom{\nu}{n+1-j}X^j .       \tag{916}
$$
首项和常数项均为 $\binom{\nu}{n+1}\ne0$。用所在根给 $\beta$ 编号，取 $\alpha=\beta_0/\beta_\lambda,\ \rho=\beta_1/\beta_\lambda$，则
$$
        \alpha^n=\lambda-1,\qquad \rho^n=-\lambda,\qquad
                       \alpha^m+\rho^m+1=0 .                 \tag{916a}
$$
这是因为三处导数依次是 $\lambda,1-\lambda,\lambda(\lambda-1)$。特别 $\lambda,\alpha,\rho$ 都是代数数。将三点重新排列，所得参数如 $1-\lambda$、$1/\lambda$ 也都满足同一系统，所用的两个比值须相应重排。反过来，给定 (916–916a) 可以令 $\beta_\lambda=1$ 恢复 (915)。

## G916b　一个不随排列改变的数

考虑
$$
                 J=\frac{(\lambda^2-\lambda+1)^3}
                               {\lambda^2(1-\lambda)^2} .     \tag{916b}
$$
将三次式平移成 $t^3+at+b$，记判别式为 $\Delta$，则 $J=-27a^3/\Delta$。确实原先 $a=-(\lambda^2-\lambda+1)/3$，$\Delta=\lambda^2(1-\lambda)^2$，且两项同时以六次齐次变换。任意复嵌入保留 (916–916a)，故每一组共轭仍满足 G914b 的锐角条件。下文要证明所有共轭都有 $0<J<1/2$。
