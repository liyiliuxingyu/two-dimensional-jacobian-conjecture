# 变量代入前的权估计

## G5761a　底变量和斜率也计权

现在取 $X,Y,C,T$ 的权为 $3,m,m-3,3m$。G5759 的两种替换都不升权，$W$ 权为 $m$，$J$ 权为 $2m$，$L$ 权至多 $4m$。若 $p$ 权至多 $w$，则
$$
                  \operatorname{wt}\lambda(p)\le w-5m+6 .
$$
负的上界表示系数为零。记 $w_h=0$ 或三为 $h$ 的权，$r=m-3$，令 $c$ 为 $C$ 的次数，对常数及零取 $c=0$。特别 $w_h+3m<5m-6$，故
$$
      \lambda(hJ)=\lambda(hJX)=\lambda(hJY)=0,\qquad
      \lambda(h)=\lambda(hX)=\lambda(hY)=0 .
$$

## G5761b　含分母的一列需要额外处理

在 $\lambda(hL W^n)$ 中将 $D$ 除去，写
$$
    \frac{\lambda(hL W^n)}D=P_n(T,C)+
                       \frac{\alpha_n(C)+T\beta_n(C)}D .
$$
由 $D$ 首一及 $K$ 为常数，
$$
          \operatorname{wt}P_n\le w_h+6-7m+mn .
$$
不能直接以同一上界约束余式。下节证明 $\alpha_n,\beta_n$ 在 $C$ 上的次数不超过 $n$。用这一界可防止斜率次数很大时倒数项提前出现。
