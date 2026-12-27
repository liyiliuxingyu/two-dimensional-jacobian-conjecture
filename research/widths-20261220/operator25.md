# 对任意首坐标检验伴随分量

## G484a　不预设反例的形状

回到整个平面 $R=\mathbb C[x,y]$。取任意非常值多项式 $U$，记
$$
               D=U_x\partial_y-U_y\partial_x .
$$
若 $U_x,U_y$ 有公共零点，不存在 $D V=1$ 的多项式解。以下假定 $U$ 无临界点，取 $E=a\partial_x+b\partial_y$ 满足 $a U_x+b U_y=1$，存在性来自零点定理。考察向量空间及其 $\mathbb C[U]$ 模结构
$$
                   \mathcal H=R/D(R).
$$
乘以 $dx\wedge dy$，这是代数 Brieskorn 模 $\Omega^2/(dU\wedge dR)$，可参见 [Dimca 与 Saito，导言](https://arxiv.org/pdf/math/9906129#page=2)。以下直接证明所需性质，不用全局有限生成性，也不预设在无穷远没有奇异值。

任一多项式向量场恰能写成 $f E+h D$，因为 $\det(E,D)=1$。令
$$
           \nabla[f]=[\operatorname{div}(fE)]
                         =[Ef+f\,\operatorname{div}E] .
$$
若更换 $E$，差为 $hD$，散度差为 $D(fh)$，故定义不变。并有
$$
        [E,D]=-(\operatorname{div} E)D
$$
作为向量场的括号，直接用 $EU=1$ 求导即得。于是 $\operatorname{div}((Dh)E)=D(Eh)$，$\nabla$ 确实在商上定义，且
$\nabla(U\alpha)=\alpha+U\nabla\alpha$。

## G484b　这个算子是向量空间上的双射

任一多项式都是某个多项式向量场的散度，对 $x$ 积分即可。按基 $E,D$ 分解，第二项散度在 $D(R)$ 中，给出满射。若 $\nabla[f]=0$，则有 $h$ 使 $fE-hD$ 散度为零。该向量场与 $dx\wedge dy$ 缩并所得的一形式是闭多项式形式，可逐项积分为 $dG$。在 $D$ 上求值，得
$$
                  D G=(dx\wedge dy)(fE-hD,D)=f .
$$
故也单射。特别
$$
              \boxed{\quad
        D V=1\text{ 有多项式解}
                 \ \Longleftrightarrow\
                    [\operatorname{div}E]=0\ \text{于 }\mathcal H .
                 \quad}                                      \tag{484}
$$
只用 $\nabla$ 可逆不能推出 $[1]=0$。

还需要 $D$ 的多项式核。若 $D Q=0$，则
$dQ=f dU$，其中 $f=E Q$ 为多项式。这可在 $E,D$ 上分别求值。再求外微分得 $D f=0$。当 $Q$ 非常值时，比较非零偏导的最高次数得 $\deg f\le \deg Q-\deg U$，只需取 $U$ 的一个次数恰为 $\deg U-1$ 的偏导。按次数归纳得 $f\in\mathbb C[U]$，积分得到 $Q\in\mathbb C[U]$。因此两个伴随分量若都满足 $D V=1$，必只差首坐标的多项式。
