# 底坐标的判别式与一个常根

## G681a　比较两个二次扩张的判别式

沿用 G677–680。写 $\mathcal L=\mathcal A T^2+\mathcal B T+\mathcal C$。必有
$$
      \Delta_t=\mathcal B^2-4\mathcal A\mathcal C
            =D E_t^2=\mathcal A^2(t-t^\iota)^2,\qquad
                            E_t\in\mathbb C[u,w].
$$
确实两个判别式生成同一个二次域，$\Delta_t/D$ 是有理函数的平方。$D$ 无平方因子且 $\Delta_t$ 是多项式，故平方根没有分母。由 G657–659 和 (677a)，在一般 $w$ 处取 $u$ 次数，在一般 $u$ 处取 $w$ 次数，得
$$
 \begin{aligned}
     j+2\deg_u E_t&\le2(B_t-\min_i M_i),\\
     qj+\ell+2\deg_w E_t&\le2(N-\min_i R_i^*).
 \end{aligned}                                                \tag{681}
$$
这里 $t$ 两根同趋于 $\gamma$，所以差的零阶至少是两者中较小者。不假定首项不再抵消。

若 (678) 是 $(1,2)$ 且截断不同，则由 G680b，$f$ 是 $x$ 的一次式的平方。所以 $\operatorname{in}_\psi\Delta_t$ 正比于 $z^{h_0}$。事实上取 (678) 关于 $t$ 的判别式即可，$x=1/(t-\gamma)$ 的换元在二次齐次式上只改变一个非零常数。因 $\operatorname{in}_\psi D$ 是常数，$\deg_z\operatorname{in}_\psi E_t=h_0/2$。由 (670)，$E_t$ 的中心根数至少为 $B_t/2$。其非零最高权部的中心根数不超过 $\deg_u E_t$，故
$$
                          j\le B_t-2\min_i M_i .              \tag{681a}
$$
不能把这一项直接用于 $(2,1)$，因为后者在 (678) 上判别式为零。

## G681b　最高式只有一个变化根

在 $(d,e)=(1,1)$ 时，(678) 关于 $t$ 的判别式为非零常数，故 $\operatorname{in}_\psi D$ 为非零常数。$Z$ 的两个展开在 $\psi$ 上的所有系数都是 $z$ 多项式，因为开方递推的除数为非零常数。$V$ 在这两张图上的系数也都是多项式，因 $B(\psi)$ 的首系数为非零常数。

选取满足 (667) 的变化图，仍有 (671)，这次 $f$ 在 $\gamma$ 只有一个单极点，且没有第二个高重根。故
$$
      d(z)\in\mathbb C[z],\qquad \deg d=h_0\nu,\qquad
                \deg d> h_0(b_1+b_2+2)/B_t .                \tag{681b}
$$
次数按 $z\to\infty$ 时 $t-\gamma$ 的 $h_0$ 阶零及 G245a 计算。此处 $d(z)$ 是 (671) 的系数函数，与整数 $d$ 区分。没有有限极点可供 G671b 制造矛盾。另一张图 $t\to\gamma$ 时，其 $V$ 可能在 $Y^{1-N}$ 以上已经出现非常数系数，故也不能直接套用 (679)。

## G681c　不能忽略的旋转

例如令 $Y^6=u$，$H$ 的截断取 $Y^3+Y$，$I=0$，$h_0=1$。设一个要扣除的表达式是 $\chi(Y)=Y^3+Y$。在 $w=\phi+zY^I$ 上，$w-\chi(Y)$ 的首系数为 $z$。在同一个中心、但把 $\phi$ 中的 $Y$ 换为 $\epsilon Y$ 的另两个旋转处，保持 $\chi(Y)$ 不动，则首系数是常数 $\epsilon-1$。因此不能对含有指定 $\chi(Y)$ 的 $w$ 多项式直接使用 (670)。原论证依赖根集对旋转不变。此例仅检验这一逻辑环节。
