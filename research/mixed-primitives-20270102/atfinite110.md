# 每一种有限根上的取值与上界

## G7410a　高重根仍有两个中心

由 [G6919](../simple-directions-20270101/verticalends103.md)、[G7303](../local-quotients-20270102/modulusthree108.md)，在每个 $c\in I$，以 $\tau=x-c$，$v$ 个 $t_i$ 为 $S_0(x)+O(\tau^3)$，$v\mu$ 个为 $\lambda_c+O(\tau^\beta)$，$\beta=1-v/u\in(0,1)$。$S_0(c)=-\mu\lambda_c$ 且 $\lambda_c\ne0$。这是 [G7329](../root-jets-20270102/othermean109.md) 的局部计算，因为 $N$ 在 $c$ 是单位。$a_j$ 在每个 $c$ 正则，[G7368](../root-jets-20270102/adjacentvalues109.md) 的形式留数公式仍给
$$
       a_j(c)=\alpha_j\lambda_c^j,\qquad
       \alpha_j=-\frac{B^j}{j-1}\binom{(j-1)/B}{j}.
$$
特别 $a_2,a_k,a_{k+1}$ 在每个 $c$ 非零。这一计算只要求按首一化后的两个极限值和它们各自的重数取余。

## G7410b　低重根可能有极

在 $a\in J$ 记各根中最大的极指数为 $d_a$。由 [G248](../rulings-20261219/orders18.md) 与 [G7311](../local-quotients-20270102/lowpoles108.md)，$0<d_a<1$。均值为有理函数，故在此正则，$S_0$ 也正则。所有 $t_i$ 的极指数至多 $d_a$，所以
$$
                       \operatorname{ord}_a a_j\ge-\lfloor j d_a\rfloor .
$$
普通有限点既无首项消失也无任何这些极点。特别 $S_0$ 是多项式，$C=a_2/\alpha_2$ 的有限极点只可能在 $J$，且至多简单。对 $a_j$ 的这个通用上界未计入同一中心的一组根在幂和中的相消。
