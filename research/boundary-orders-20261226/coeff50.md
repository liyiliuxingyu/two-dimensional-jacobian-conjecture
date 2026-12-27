# 目标正好取到轴的高度

## G2143a　除去厚轴的首因子

在 G2142 中令 $W_*$ 等于一条或多条轴点的高度。以 $P\sim *$ 表示 $W_P=W_*$，按分数幂级数恒等判断。固定一般的 $S$，在 $P$ 的图上解 $U=S$，取 $v(0)=v_P$。此点 $v_P\ne0$，商图在该点局部同构。记
$$
        U(0,v)=c_i v^{D_i}+\cdots,\qquad
        W-W_P=\lambda_P\rho^{e_P}+\cdots .
$$
计算外积，与 (2134) 同理，
$$
       \lambda_P=-\frac{\gamma a_P S}{e_P U_v(0,v_P)},\qquad
       |\lambda_P|\sim C_i |S|^{1/D_i},\quad
       C_i=\left|\frac{\gamma a_i}{e_iD_i}\right|
                                     |c_i|^{-1/D_i}.          \tag{2143}
$$
$\lambda_P$ 的相位可能随图标号改变，其模不变。相应局部范数除以 $(W-W_P)^{a_P}$ 后，在 $W_P$ 处的模为 $|\lambda_P|^{-a_P}$。

## G2143b　普通部分的两个数

记普通原像组成的多重集为 $\mathcal R_*$，即在该块内删掉 $X=0$ 的全部原像。由 (2142)、(2143)
$$
  \boxed{\begin{aligned}
     \#\mathcal R_*&=n_c-\sum_{P\sim *}e_P ,\\
     \sum_{Q\in\mathcal R_*}b(X_Q)
         &=\frac1{d_c}+\sum_{P\not\sim *}a_P b(W_*-W_P)
                                   -\sum_{P\sim *}\frac{a_P}{D_P}.
  \end{aligned}}                                               \tag{2143a}
$$
这里 $b$ 始终用 $S^{-1}$ 计。先在每个固定 $S$ 上令 $W\to W_*$ 取首因子模，最后才让 $|S|\to\infty$。这些原像均由代数方程给出，允许再作共同的有限开根以固定标号。$X^{pL_0}S$ 在整块有界，故每个普通项至少 $1/(pL_0)$。若 $W_*\to0$，由 (469a) 有 $Z\to0$，所以每项严格大于该界。特别两行同时为零或同时为正。

对 $W_*\to0$ 的代数测试值，若没有同高点，两式也成立，同高求和按空和处理。
