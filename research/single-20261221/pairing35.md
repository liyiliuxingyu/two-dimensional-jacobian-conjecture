# 给定最低项后的成对留数

## G873a　围绕 X 等于零的另一种权

设 $s=\deg D\ge2,\ m=k+1-s\ge1$，写 $g(X)=X^m\psi(X)$，$a=\psi(0)\ne0$。这里 $s$ 不再是分离阶，$m$ 也不再是次数参数。引入
$$
         z=X^{s-1}w,\qquad R=f^mT=z+\psi(X),\qquad
              W=w+g_{k+1}X+g_k .
$$
$R,W\in\mathcal R$，因为 $W=T f^k-\sum_{i=1}^{k-1}g_i f^{k-i}$ 在第二张图正则。记
$$
                  e=(s-1)(k-1)-1 .
$$
对非零 $H\in\mathcal R$，在 $w=X^{1-s}z$ 下写
$$
               H=X^\lambda(H_0(z)+O(X)),\qquad H_0\ne0 .
$$
$\lambda$ 可为负。由 (871) 得
$$
    \Lambda(H)=[X^e]\int_0^{-\psi(X)}
               H(X,X^{1-s}z)\, z^{k-2}\,dz .                 \tag{873}
$$
若 $\lambda>e$ 即为零；若 $\lambda=e$，只需算 $H_0$ 在 $0,-a$ 两端的加权积分。

## G873b　随意指定测试因子

取 $j\ge0$ 足够大使 $t=e-\lambda+(s-1)j\ge0$，再取任意 $N\ge0$ 使 $mN\ge t$。则
$$
             G_N=X^t W^j R^N\in\mathcal R .
$$
第一张图上显然正则，第二张图上 $X^t R^N=f^{mN-t}T^N$。在上述权下 $W$ 的初项为 $X^{1-s}z$，$R$ 的初项为 $z+a$。于是 $HG_N$ 的最低次数正是 $e$，且
$$
             \Lambda(HG_N)=\int_0^{-a}
                     H_0(z)z^{j+k-2}(z+a)^N\,dz .            \tag{873a}
$$
