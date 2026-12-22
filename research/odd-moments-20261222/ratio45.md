# 复合指数和重根的共同处理

## G1725a　保留首个非整数指数

现在撤去 G1719 的素数与无重根条件。用 G1717–1718 的真幂记号，写
$$
           \gamma=\beta/h,\quad u=h/\gcd(\beta,h)>1,\qquad
                         x_0=\frac e{1+\gamma}.
$$
已从 $B$ 中减去 $A$ 的局部多项式，故 $A,B$ 的首次加权首式为 $G^h$ 与 $c_\beta G^\beta$。在原轴上 $B$ 的零阶恰为 $m\gamma$，不是 $m$ 的倍数。由 $m\gamma<e\rho+1-m$，$\rho\le d\le m/2$，$e\ge6$，有 $x_0>1$。故在 $j=e-1$，
$$
             \frac{t_\alpha(j)}{e}
                       =m(1-1/x_0).                          \tag{1725}
$$
这里 $x_0$ 只是一个比值，不是临界点的位置。

## G1725b　一般一层的记号

以下允许取有限 Puiseux 扩张。用 $s$ 的有理数阶，部分平移后写
$$
 y=\psi(s)+s^\sigma X,\qquad
 A=s^L\{\Phi(X)+\cdots\},\qquad
 B=s^{\gamma L}\{\Psi(X)+\cdots\}.
$$
始终有 $\psi(0)=0,\ \sigma,L>0$。省略项有严格正的附加阶，首式次数为 $n,\gamma n$，$n\ge2$，且 $\Phi$ 有至少两个不同根。第一次取 $\sigma=1/\rho,\ L=\lambda,\ n=m$。在这些坐标中
$$
                    J_{s,X}(A,B)=s^{e-1+\sigma}\cdot\text{单位}.
$$
右侧的首系数为非零常数，因为原单位取在原点，平移的导数项相消。故
$$
       (1+\gamma)L\le e+\sigma .
$$
等号时 $L(\Phi\Psi'-\gamma\Phi'\Psi)$ 为非零常数，$\Phi$ 根单纯，称为终止层。严格不等时 $\Psi$ 为 $\Phi^\gamma$ 的常数倍，特别每个根重数被 $u$ 整除。
