# 对任意多条标记保留第三个原函数

## G3404a　次数界必须随参数改变

以下保留单前缀和 $W=3$，允许任意标记数 $n\ge2$ 及符合 [G3069](../projection-gap-20261228/setting57.md) 的 $r$。恢复未伸缩的 $u$。有 $N=\prod(1-\delta_i u)$，根 $\lambda_i$ 互异非零，$N(0)=1$。仍置 $B(v,u)=\sum_{i\ge0}B_i v^i$ 为 G3392b 的根式，$B_0=N,\ B_1=C,\ B_2=D,\ B_3=E$。改记
$$
  e=2R-1,\quad l=e-1,\quad \rho=R-p/r=(n-1/r)/3,\quad
                a=\lceil\rho\rceil,\quad b=\lceil2\rho\rceil .
$$
$rm=3p-1,\ m+n=3R$ 给 $3\nmid n$ 及 $rn\equiv1\bmod3$。因此
$$
\begin{array}{c|ccccc}
 & n & a & b & a+b & \deg E\ \text{的上界}\\ \hline
 r>3 & 3j+1 & j+1 & 2j+1 & n+1 & 0\\
 r>3 & 3j+2 & j+1 & 2j+2 & n+1 & 0\\
 r=2 & 3j+2 & j+1 & 2j+1 & n & 0\\
 r=1 & 3j+1 & j   & 2j   & n-1 & 1
\end{array}
$$

## G3404b　组内两个偏差首次相乘之前

有
$$
       B_i\in\mathbb C[u],\qquad
            \deg B_i\le n-\lceil i\rho\rceil,\qquad 0\le i\le5 .
                                                               \tag{3404}
$$
G3393 的组内计算在六阶之前只需把各阶偏差分别取平均，非零负中心处无极点。正中心及零点的证明不变。另一方面 [G3150](../projection-gap-20261228/inversejet57.md) 的逐项上界给 $\deg [v^i]B^p\le pn-\lceil i\rho\rceil$。按 $i$ 归纳减去不含 $B_i$ 的项，每项已满足此界，因为多个上取整之和不小于总和的上取整。再除 $pN^{p-1}$。若 $3p-i$ 太小，原多项式中没有的项按零处理。此处 $p\ge3$，所以这五阶都低于 $3p$。
