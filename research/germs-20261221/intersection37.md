# 零纤维上的重数

## G1014a　沿根求导

沿 G1004，设 $v=w(s)$ 是 $A=0$ 的一个根，其最后分离结点的数据为 $a,\rho,\theta$。因该根为 $F$ 的单根，沿它有 $\operatorname{ord}_s A_v=a-\rho$。故
$$
 \begin{aligned}
        \frac{dB(s,w(s))}{ds}
             &=-s^{e-1}K(s,w(s))/A_v(s,w(s)),\\
    \operatorname{ord}_s B(s,w(s))
             &=e+\rho-a=a(\theta-1)>0 .                     \tag{1014}
 \end{aligned}
$$
$B(0,0)=0$ 且特征为零，所以积分确实将阶提高一。特别 $A,B$ 在原点没有公共曲线分量。

## G1014b　交数的恒等式

记 $I$ 为在原点的形式交数，约定与单位的交数为零。若 $G(0,v)$ 有有限阶，则 $I(G,H)$ 等于沿 $G=0$ 的全部局部 Puiseux 根计算的 $H$ 阶之和，计入重数。这由预备定理后取乘法行列式即得。具体说，除去单位后模 $G$ 是 $\mathbb C[[s]]$ 上有限自由模，$H$ 的乘法余核长度为行列式的阶，而开根域中该行列式是根上取值的乘积。

因此由 (1014)、G1005b 以及交数的对称性，
$$
 \begin{aligned}
    I(A,B)&=Ne-I(A,A_v)=Ne-\sum (r-1)a,\\
    \Delta_0:= I(A_v,B_v)&=(N-1)e-\sum (r-1)a,\\
           \boxed{\quad I(A,B)=e+\Delta_0 .\quad}
 \end{aligned}                                                \tag{1014a}
$$
两式都遍历整棵分离树。若 $N=1$，由隐函数定理同样有 $I(A,B)=e$，此时 $\Delta_0=0$。
