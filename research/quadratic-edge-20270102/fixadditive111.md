# 把第一层写成保留二形式的变换

## G7553a　先去掉目标加法

依 [G7550](recoverfirst111.md) 选 $\omega=0$，在 $p=Xs^k$ 坐标下写
$$
 \begin{aligned}
  F&=z^k A(p)+z^{k-1}\epsilon(k A-rp A')+z^{k-2}N_*(p)+\cdots,\\
  G&=z^r D(p)+z^{r-1}\epsilon(r D-rp D')+z^{r-2}V_*(p)+\cdots .
 \end{aligned}
$$
因为 $q$ 与 $p$ 的差只依赖 $z$，所有系数仍为 $p$ 的多项式，次数分别不超过 $3k,3r$。在 $p=0$ 上两个目标只含 $z$ 的非正次，所以 $N_*(0)=0$。若 $r>2$，也有 $V_*(0)=0$。

当 $r=2$，第二式的 $z^{r-2}$ 是常数层，可从 $G$ 减去 $V_*(0)$。这次只使用该常数归一，保留行列式与两个坐标环。

## G7553b　引入可逆的形式平移

取
$$
              \zeta=z+\epsilon,\qquad
                     \pi=p(z/\zeta)^r .
$$
这是在 $z=\infty$ 的有理变换，逆式为 $z=\zeta-\epsilon,\ p=\pi(\zeta/z)^r$。其中 $\pi$ 暂记新的一元参数，与 [G7533](firstdet111.md) 的取模同态无关。把 $\zeta^k A(\pi),\zeta^r D(\pi)$ 按 $z$ 展开，即给上节最高两层。要比较第三层，须先验证该变换保留所需的行列式。
