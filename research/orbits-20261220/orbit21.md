# 任意循环层的同时换图

## G352a　先保留原图的全部分类

仍不作最小性假设。取 [G346](../contact-20261220/symmetry20.md) 的函数域自同构群的任一阶 $d>1$ 的子群 $\Gamma_d$。令 $c$ 为共同中心，$X=x-c$。把作用写为点变换
$$
 \begin{aligned}
      g_\lambda(X,y)&=(\lambda X,\lambda^{-1}y+R_\lambda(X)),\\
      R_\lambda(X)&=H(\lambda X)-\lambda^{-1}H(X),\qquad
      H(X)=-\frac{[y^{N-1}]U(c+X,y)}{N[y^N]U(c+X,y)} ,
                           \qquad \lambda^d=1 .
 \end{aligned}                                                 \tag{352}
$$
由 G350c，每个 $R_\lambda$ 没有简单极项，在无穷至少二阶趋零。记 $\mathcal L_b$ 为 $X=b$ 处 G351 的全部可能直线，含原图的直线 $E_b$。它们对应的是 $\mathcal H_{c+b}$。$\Gamma_d$ 把 $\mathcal L_b$ 双射到 $\mathcal L_{\lambda b}$，因为 $X$ 只作缩放，横截和底重数保持。

固定 $b\ne0$，设 $\mathcal O=\{\lambda b:\lambda^d=1\}$。把原图在这些值上的 $d$ 条线搬回 $b$ 处，令
$$
        \mathcal T_b=\{g_\lambda^{-1}E_{\lambda b}:\lambda^d=1\},
          \qquad k_{\mathcal O}=|\mathcal T_b| .
$$
准确的分组条件是 $R_\lambda,R_\mu$ 在 $b$ 处经逆变换后的两个极部相同。具体地，$g_\lambda^{-1}E_{\lambda b}$ 在 $b$ 处用 $-\lambda R_\lambda(X)$ 的极部表示。两线相同当且仅当 $g_\mu g_\lambda^{-1}$ 在 $E_{\lambda b}$ 的一般点正则地落入原图。故 $k_{\mathcal O}$ 不依赖代表元且可从 (352) 直接计算。一个组里代表的原线数目无需相等。若 $k_{\mathcal O}>1$，则 G351b 给
$$
             k_{\mathcal O}\le\sum_{E\in\mathcal T_b}B(E)
                                        \le T_{c+b}<B .
$$
非平凡组只发生于有限多个轨道。即使某个 $\mathcal L_b$ 有额外候选，也不一定被 $\mathcal T_b$ 选中。

在 $X=0$，群在 $\mathcal L_0$ 上自由作用。若某非恒等元保持一条这样的线，将其换为原线，(352) 在该图若沿线没有极点，就在直线上给斜率为 $\lambda^{-1}\ne1$ 的一次变换，有不动点。由 $\pi$ 的局部逆，不动点附近该群元必须恒等，矛盾。若有极点，则不保持该线。因此 $d\mid|\mathcal L_0|$，每个轨道的 $B(E)$ 相同，且
$$
             d\sum_{E\in\mathcal L_0/\Gamma_d} B(E)
                                     \le T_c<B .              \tag{352a}
$$
求和每轨道取一个代表。全体平面图上的群作用也自由，所以不同图的总数 $\prod_b|\mathcal L_b|$ 是 $d$ 的倍数。

## G352b　第二类边界的精确数目

设 $g:S\to W=S/\Gamma_d$，$h:W\to\mathbb A^2$ 为剩余有限映射。全扩张不是 Galois，见 G345c，因此 $h$ 次数大于一。以所选平面图 $U_0$ 作原平面，用 [G333](../contact-20261220/intermediate20.md) 的两类。这里
$$
           g^{-1}g(U_0)=\bigcup_{\lambda^d=1} g_\lambda U_0 .
$$
有限群商的各点纤维是群轨道。由 G350–351，右边超出原平面的部分只有整条直线。具体地，中心有 $d-1$ 条。非中心的轨道在每个底点有 $k_{\mathcal O}-1$ 条。没有其他底点或水平曲线。故第二类原边界的数目是
$$
               d-1+d\sum_{\mathcal O}(k_{\mathcal O}-1).      \tag{352b}
$$
这些边界全部未分歧，$g$ 在这个并集上也无分歧，因为非恒等元在 $\pi$ 局部可逆处没有不动点。每条第二类曲线在商中的原像是 $d$ 条不同的线。非中心的一组如果已经包含 $d$ 条原线，就不贡献第二类曲线。这个例外只在 $k_{\mathcal O}=1$ 出现。

## G352c　选择一张群作用最简单的图

每个非中心轨道选一个底点 $b$，在 $b$ 处保留原线，在 $\lambda b$ 处保留 $g_\lambda E_b$。$b\ne0$ 时作用在底上自由，选择相容。中心保留一条任意可行线。由 G351a 各点独立，这确实给一张新平面图，且无需改变函数域或矩形。实际上按整个自同构群作一次即可同时适用于全部子群。

于是可令全部 $k_{\mathcal O}=1$。在新图中，(352) 的每个平移项仅在零处可能有极。非恒等元在零处一定有极。这里的 $H$ 已用新图重算，仍在无穷趋零。令
$$
    H_0(X)=\sum_{\substack{k\ge2\\d\nmid k-1}}
                       h_k X^{-k},\qquad h_k=[X^{-k}]_0 H(X).
$$
则
$$
 \begin{aligned}
       R_\lambda(X)&=H_0(\lambda X)-\lambda^{-1}H_0(X),\\
       \gcd\big(d,\{k-1:h_k\ne0\}\big)&=1 .
 \end{aligned}                                                 \tag{352c}
$$
第一式两边在零处有相同极部，在别处无极且无穷取零。公因数若大于一，某个非平凡乘子就会使整个差为零。要注意 $H$ 自身仍可以有非中心极点，它们的贡献在差中相消。

式 (352c) 说明非中心极点可以通过更换**源的开集**全部消去。不能据此声称最初给定的有理变换在非中心处一定正则。这样的更换保留第一类与第二类之和的边界总数，却可能改变这两类的分配。
