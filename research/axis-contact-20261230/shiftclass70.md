# 等权情形的第 l 步只改变一个方向

## G4239a　未知系数的乘子

令 $s=2\nu,\ \nu\ge2$，取 G4237 的任一非零允许方向 $c$。写
$$
     \phi(Y)=Y^\nu\left(c+\sum_{l\ge1} c_lY^l\right).
$$
在权 $2(\nu m+l)$ 处，$c_l$ 第一次出现，贡献为
$$
         c_l E(0)\,\partial_c\big(Y^l(X-cY^\nu)^m\big).
$$
其余贡献只用已经确定的低阶系数。若 $l+\nu\epsilon\equiv-1\bmod 2\nu$，由 G4238 整个权上的余式为零，故此步自由。以下假设不在这组同余类中。

## G4239b　随阶数移动的参数

仍记 $m=2r+\epsilon$。对 $Y^l(X-cY^\nu)^m$ 重做 G4234，$M_j$ 的指数都多一个 $Y^l$。相邻比只将 $A$ 换成
$$
       A_l=\epsilon/2+(l+1)/(2\nu),\qquad C=\epsilon+1/2=A+B .
$$
$Y^l M_0$ 的类非零，依据 G4238。因此除一个与 $c$ 无关的非零常数，余式系数为
$$
        c^\epsilon H_r(A_l,C;c^2),\qquad
        H_n(a,b;v)=\sum_{j=0}^n\binom nj\frac{(a)_j}{(b)_j}v^j .
$$
要使 $c_l$ 唯一可解，只需证明该式对 $c$ 的导数在已选方向不为零。
