# 单项式的余项与递推

## G1740a　全部余项只含一个变量

对整数 $i\ge0,\ j\ge1$，有
$$
  w^j y^i =
    D\left(\frac{w^{j-1} y^{i+1}}{2(i+1)}\right)
     +\frac{n(j-1)}{2(i+1)} w^{j-2} y^{i+n} .
$$
当 $j=1$ 时最后一项为零。反复降次后，奇次 $j$ 全在 $D$ 的像中，$j=2k$ 时除去一个 $D$ 的像，余下
$$
        C_k(i)y^{i+kn},\quad
        C_k(i)=\prod_{\ell=0}^{k-1}
          \frac{n(2k-2\ell-1)}{2(i+1+\ell n)},\qquad C_0=1 .
$$
这是明确的减法，不需要断言 $D$ 的像是理想，也没有假定这些余项在线性商空间中独立。

## G1740b　选择一元单位消去余项

设 $H(y)=\sum_{j\ge0}h_j y^{j\Delta}$，$h_0=1$。展开 (1739) 右边，其中 $w^{2k}$ 项有 $i=d(K-2k)+j\Delta$。它在上面减法中的余项次数正好为 $dK+(j+k)\Delta$。偶次项二项展开的符号都为 $(-1)^K$。故取
$$
  h_m=-\sum_{k=1}^{\min(m,\lfloor K/2\rfloor)}
       \binom K{2k} C_k\big(d(K-2k)+(m-k)\Delta\big) h_{m-k}
                       \qquad(m\ge1).                         \tag{1740}
$$
除 $(-1)^K y^{dK}$ 外的余项全部抵消。不必除以随 $m$ 变化的未知量。
