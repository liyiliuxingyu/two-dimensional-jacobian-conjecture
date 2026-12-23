# 每个分离阶都有一个代数原函数

## G735a　在固定大 U 上作形式反解

仍用 $\omega=(df/f)\wedge dW=dU\wedge dV$，此处只要求 $U,V$ 是 $W$ 的多项式，系数在 $\mathbb C(f)$ 中。取有限 Puiseux 式 $P_0(f)$、有理数 $\sigma$，在
$$
       W=P_0(f)+f^\sigma z,\qquad
       U=f^{-A}\big(P(z)+O(f^\epsilon)\big),\quad A>0 ,
                                                               \tag{735}
$$
假设 $P$ 非零、$\epsilon>0$。于是
$$
         \boxed{\quad L'+\frac{\sigma}{A}\frac{P'}P L=1
                       \quad\text{有 }L\in\mathbb C(z).\quad} \tag{735a}
$$

取 $T=U^{-1/A}$。在 $\mathbb C(z)$ 的有限代数扩张中，
$$
                 f=T\big(P(z)^{1/A}+O(T^\epsilon)\big).
$$
确实统一清除分母后，令 $f=T v$，首方程关于 $v$ 是非零常数次幂等于一般非零值，所以可选一根作形式隐函数提升。所需的开根都可先并入一个有限扩张。$P_0$ 在外积中不贡献。由
$$
           d\log U\wedge d(UV)=
                          f^\sigma d\log f\wedge dz
$$
在固定 $T$ 下有
$$
   \left.\partial_z(UV)\right|_T
               =-T^\sigma\big(P^{\sigma/A}+O(T^\epsilon)\big)/A .
$$
于是 $P^{\sigma/A}$ 有代数原函数，即 $-A$ 乘 $UV$ 的 $T^\sigma$ 项系数。用该原函数除以 $P^{\sigma/A}$ 得 (735a) 的代数解。取有限扩张中的归一化迹就给有理解，因为在特征零中导数延拓唯一，与嵌入可交换。全程没有把较早的 $T$ 项强行设为零。

## G735b　有理解在哪些根能有极点

令 $c=\sigma/A\ne0$，$m$ 为 $P$ 的一处根重数。$L$ 的首阶 $j\in\mathbb Z$ 如不消去，在左边给阶 $j-1$，首乘子 $j+c m$。故在该根，
$$
    j=1,\quad\text{或}\quad c m\in\mathbb Z_{>0},\ j=-c m .
                                                               \tag{735b}
$$
而 $c m=-1$ 时无解。$P$ 外不可能有极点。在无穷处记 $n=\deg P$，令 $L\sim a z^d$。必有 $d\ge1$，且 $d>1$ 必须 $d=-c n$，$c n=-1$ 同样不可能。故 $c<0$ 时 $L$ 为多项式并在每个不同根处有单零，$c>0$ 时无穷处次数差恰为一。
