# 独立审查反向行列式判据

## G3826a　有限变换串的输入

本组脱离二次正规化的几何假设，单独研究 [G630](../discriminant-20261220/criterion30.md)。从 $W=y,\ Q=x,\ \beta=0$ 及首一 $a$ 次多项式 $D_0$ 出发，$a\ge1,\ D_0(0)\ne0$。使用 [G623](../discriminant-20261220/moves30.md) 和 [G629](../discriminant-20261220/exchange30.md) 的任意有限次变换，末端参数仍记作 $\beta,D$。这里 $\beta$ 表示旧 $b'$，$D$ 是一元多项式，和上组的判别式分开。记
$$
       f=WQ^2-\beta Q,\quad S=Q D(f),\qquad
                   -dx\wedge dy=J\,dW\wedge dQ .
$$
考察是否存在 $B,F\in\mathbb C[W]$ 及 $H\in\mathbb C[W,W^{-1},Q]$ 使
$$
 \begin{aligned}
     U&=WQ^2+2B(W)Q+F(W),\quad 2B(0)=-\beta ,\\
                     U_W H_Q-U_Q H_W&=J .                    \tag{3826}
 \end{aligned}
$$
此处按旧稿把二次首坐标写在第一位。记 $G=F-B^2/W$。本组先设 $G$ 在无穷的极阶 $q>1$，不假定它为奇数。

## G3826b　要限制的量

末端若有固定 $W$ 的多项式平移，先把它吸收到 $B,F$，不改变 $G$。次数一时还需先合并可约的交换串。下文将在化简后证明，若 (3826) 成立，必有
$$
              q\ \text{为奇数},\qquad \deg B=(q+1)/2 .
$$
奇次数但平移首项非零的情形需要进一步求证。这里不预设所有候选都能归约到 (3826)。
