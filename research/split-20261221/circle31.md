# 化为单位圆上的一个代数微分

## G673a　低重根的位置由二次函数确定

仍在 G672b 的曲线上。取 $x$ 为 $t$ 的一次分式变换，使 $\gamma_1,\gamma_2$ 分别对应 $0,\infty$。再缩放 $x$ 使
$$
       T=x+x^{-1},\qquad f(t)=a(T-c_*),\qquad a\ne0,\qquad
                    x(\infty)=\rho\in\mathbb C^\times .
$$
因为 $f$ 只有这两个单极点，$x$ 和 $1/x$ 的系数都不为零。写 $\nu=k+\alpha$，$k$ 非负整数，$0\le\alpha<1$。

在 $\gamma_i$ 处，$c\lambda^I$ 有理给出 $I v\equiv1\pmod{h_0}$。又由 G667a 和 Bézout 等式，$\lambda$ 是 $c$ 的一个整数幂乘 $t$ 有理函数。因此
$$
                     d/z^v\in\mathbb C(t).
$$
确实 $d=-R/(N\lambda)$ 也是这种单项式，比较在 $\gamma_i$ 的阶就确定了幂模 $h_0$ 的余数。故在 $t$ 上任一点，$d$ 的有理阶与 $\nu\operatorname{ord} f$ 相差整数。

若 $\alpha=0$，不存在低重根。因为任一低重根 $b'$ 处 $d$ 的阶为 $1-a_{b'}/B_t\in(0,1)$。此时 $\lambda$ 正比于 $(t-\gamma_1)^{k+1}(t-\gamma_2)^{k+1}$，而 $d$ 有理，$d'=-1/(N\lambda)$ 在 $\gamma_1$ 的留数非零，矛盾。具体看 $(t-\gamma_2)^{-k-1}$ 在 $\gamma_1$ 的第 $k$ 次项即可。故 $0<\alpha<1$，$h_0$ 是 $\alpha$ 的既约分母。

在 $f$ 的每个 $s$ 重零点处，若 $s\alpha$ 非整数，则必为有限低重根，且
$$
                    a_{b'}/B_t=1-\{s\alpha\}.
$$
这里花括号为小数部分。因为 $d$ 在 $t=\infty$ 是单位，在其他有限非高重根的阶为零或一，只有低重根才有非整阶。反过来，低重根必须这样出现。由 $\deg P/B_t=2+\lambda_\infty$ 还有
$$
               \lambda_\infty=2\nu+
                         \sum_{\text{低重根 }b'} a_{b'}/B_t .   \tag{673}
$$

## G673b　对数坐标下的微分

令 $W=x\,\partial_x d$。若 $f$ 有两个单零点，或有二重零点且 $\alpha>1/2$，则 $\lambda_\infty=2k+2$，且
$$
        W=C\, x^{-k-1}(x-\rho)^{2k+2}(T-c_*)^{\alpha-1}.
                                                               \tag{673a}
$$
若 $f$ 有二重零点 $x=\sigma\in\{1,-1\}$ 且 $\alpha\le1/2$，则 $\lambda_\infty=2k+1$，且
$$
            W=C\, x^{-k-\alpha}(x-\rho)^{2k+1}
                              (x-\sigma)^{2\alpha-1}.          \tag{673b}
$$
常数 $C$ 在两式中均非零，分数幂在同一分支上取。直接用 $W=-x(\partial_x t)/(N\lambda)$。$x=0,\infty$ 是有理极阶 $\nu$，$\rho$ 是 $\lambda_\infty$ 阶零点，低重根给极阶 $a_{b'}/B_t$，其余点没有零极。与右边逐点相符，取 $h_0$ 次幂比较即证。$\alpha=1/2$ 时允许 $\rho=\sigma$，因这时没有低重根。

由 (672)，$W/z^v$ 在 $x=0,\infty$ 的值互为相反数，因在对数导数下首项分别乘 $-\nu,\nu$。对 (673a)，$W/z^v$ 正比于 $(x-\rho)^{2k+2}/(x^2-c_*x+1)^{k+1}$。对 (673b)，相应表达式正比于 $((x-\rho)/(x-\sigma))^{2k+1}$。这里可由 $d/z^v$ 有理而固定全局常数。故分别要求
$$
                  \rho^{2k+2}=-1,\quad\text{或}\quad
                       (\rho/\sigma)^{2k+1}=-1 .              \tag{673c}
$$
两种情况都有 $|\rho|=1$。
