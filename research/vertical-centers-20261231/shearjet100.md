# 只有最高短边系数参与平移选择

## G6680a　严格排除下一层的贡献

记
$$
       L(z)=[\widehat v^{\,n_0}]P,\qquad
       L^\circ=L(z)/(c z^{D_0}),\qquad
       \rho^\circ=\rho(z)/(h_l z^l).
$$
两者无穷常数项都是一。任一含 $\widehat v^j,\ j<n_0$ 的单项式，其 $z$ 次数至多 $D_0-1$，因为最高 $z$ 项是纯幂。故代入 $\tau\rho$ 后总降次至少 $l+1$。于是
$$
        P_\tau/(\lambda_\tau^N z^N)
           =L^\circ(\rho^\circ)^{n_0}+O(z^{-l-1}),\qquad
        S=h_l[z^{-l}]\,(L^\circ)^{-1/N}
                             (\rho^\circ)^{1-\theta}.
$$
这证明 $S$ 与 $\tau$ 无关。若没有先归一最高 $z$ 项，降次可能只有 $l$，会误差一项。

## G6680b　有理性排除齐次解

$F(\tau)$ 属于 $\mathbb C(v,\tau)$。以 $Y/\lambda_\tau$ 为首一变量反演 $z$，各步只在该系数域中运算，故 $[Y/\lambda_\tau]\,(P_\tau Q_\tau)=\lambda_\tau[Y]\,(P_\tau Q_\tau)$ 在该域中。若 $F-\tau S/(1-\theta)$ 非零，它的对数导数为 $\theta/\tau$，而非零有理函数在零处的阶是整数，矛盾。取 $\tau=1$，
$$
        \boxed{\quad R_*(v)=\frac{h_l}{1-\theta}
                 [z^{-l}]\,(L^\circ)^{-1/N}
                                  (\rho^\circ)^{1-\theta} .\quad}
$$
该式中 $v$ 只出现在 $\rho^\circ$ 的第 $l$ 阶，恰给系数一。积分常数因此已由有限截断确定。
