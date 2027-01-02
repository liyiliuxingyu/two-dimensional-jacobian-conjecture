# 单根首系数的两种可能

## G1256a　线性解

假定 $A$ 只有一个不同的根，平移取 $A(x)=x^a$。这包含 $b\nmid a$ 的整个情形，见 [G247c](../rulings-20261219/rectangle18.md)。由 (1255a)
$$
        G(x)=c_0 x+c_1 x^{a/b},\qquad c_0=b/(b-a),
$$
其中第二项只允许 $a/b$ 为整数时非零。若 $c_1=0$，假定两极限皆非零，便有 $x=z r$，从而 $z^{a-b}=1$，矛盾。因此对任意 $n$ 都有 $x=r=0$。

## G1256b　不可随意去掉的积分常数

若 $c_1\ne0$，记 $l=a/b$，由 [G247c](../rulings-20261219/rectangle18.md) 有 $l\ge3$。仍假定 $x,r$ 非零，置 $v=r/x$。由 (1255)、(1255b)
$$
       z v^l=\epsilon,\qquad
         c_0(1-zv)+c_1(1-\epsilon)x^{l-1}=0,\qquad
                                \epsilon^b=1 .                \tag{1256}
$$
$\epsilon=1$ 时同样矛盾。否则 $[\mathbb C(v):\mathbb C(z)]=l$，且
$$
              x^{l-1}=\frac{-c_0}{c_1(1-\epsilon)}
                                       (1-\epsilon v^{1-l}).
$$
右边有简单的非零零点，由该点的 Eisenstein 判别，扩张次数恰为 $l-1$。于是
$$
                  [\mathbb C(z,x,r):\mathbb C(z)]=l(l-1).
$$
这个域包含在 $Y=\infty$ 的某个剩余域中，故其次数不超过 $n$。可见只要 $n<l(l-1)$，所有极限仍只能为零。此处若不保留 $c_1$，就会错误地跳过一整类可能的剩余扩张。
