# 两个变量的差商给出整个对偶

## G1962a　差商行列式

沿用 G1961。按坐标先后替换定义矩阵 $D$，使
$$
 H(z)-H(w)=D(z,w)(z-w),\qquad D(z,z)=dH(z).
$$
在 $B\otimes_A B$ 中记 $\Delta=\det D(z,w)$，第一份坐标为 $z$，第二份为 $w$。这是有限自由 $A$ 模，模 $t$ 后两组坐标均幂零，故可代入形式级数。用伴随矩阵得
$$
 (z_i-w_i)\Delta=0,\qquad
 \Theta:\operatorname{Hom}_A(B,A)\longrightarrow B,\quad
             u\longmapsto (1\otimes u)\Delta .
$$
对任意 $b\in B$，$b(z)-b(w)$ 在坐标差生成的理想中。故按 $(bu)(c)=u(bc)$ 的作用，$\Theta$ 是 $B$ 线性的。

## G1962b　证明像中有单位

令 $t=0,z=0$。所得矩阵 $D(0,w)=Q(w)$ 满足 $F=Qw$，其中 $F=H(w)-H(0)$。取足够大的 $N$，写
$$
 (w_1^N,w_2^N)^{\rm t}=V F,\qquad
 VQ=\begin{pmatrix}w_1^{N-1}&0\\0&w_2^{N-1}\end{pmatrix}
       +\begin{pmatrix}a\\ b\end{pmatrix}(-w_2,w_1).
$$
第二式因每行之差与 $w$ 内积为零。于是
$$
 \det V\det Q=w_1^{N-1}w_2^{N-1}+b w_1^N-a w_2^N .
$$
而 $\det V$ 乘 $F$ 的每一项都在 $(w_1^N,w_2^N)$，这是第一式再乘伴随矩阵的结果。若 $\det Q\in(F_1,F_2)$，上式模此幂理想将矛盾。故 $\Delta$ 在第一份取剩余域后给出第二份 $B/tB$ 中的非零元。

在 $B/tB$ 取一个在此元上非零的复线性泛函，借助自由基提升为 $u$。于是 $\Theta(u)$ 为单位，$\Theta$ 满射。两边是同秩自由 $A$ 模，故为同构。本证明允许一般纤维非约化。有关完全交与不同理想的背景可参照 [Stacks 第 49.12 节](https://stacks.math.columbia.edu/tag/0BWB)，这里直接验证了所用的对偶生成元。
