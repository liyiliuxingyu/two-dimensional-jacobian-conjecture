# 二阶变分的根公式

## G1921a　先定乘积再定根

取 G1903 的一般次数，令 $\epsilon=\theta+1$。在 $\theta=-1$ 的一个固定子集 $E$ 上用 G1909a 的局部唯一解，并令
$$
  H=FG=1-t^D+\epsilon V+\epsilon^2 W+O(\epsilon^3),\qquad
  S_n(\epsilon)=S_n+\epsilon R_n+\epsilon^2 T_n+O(\epsilon^3).
$$
这里 $S_n(\epsilon)$ 是 $F$ 的全部根的倒数的 $n$ 次幂和。$T_n$ 是泰勒系数，等于二阶导数的一半。$V,W$ 均无常数项与 $D$ 次项。

由 $H'=\epsilon(F'/F)H+(m\epsilon-D)t^{D-1}$，在 $1\le k<D$ 处有
$$
 [t^k]V=-S_k/k,\qquad
 [t^k]W=\frac1k\left(-R_k+
                  \sum_{r=1}^{k-1}\frac{S_r S_{k-r}}r\right).       \tag{1921}
$$
其中 $R_k$ 由 (1813) 给出，对全部这些 $k$ 有效。

## G1921b　根的第二次移动

标记 $\xi\in E$ 对应的根的倒数为 $\xi(1+\epsilon a+\epsilon^2 b+\cdots)$，令 $\mathcal E=t\,d/dt$。将根代入 $H$ 得到
$$
    a=-V(1/\xi)/D,\qquad b=\frac{D+1}2 a^2+
                    \frac{a(\mathcal E V)(1/\xi)-W(1/\xi)}D .
$$
因 $\xi\in E$，单位根求和给出 $(\mathcal E V)(1/\xi)=m-D$。于是 $T_n=n\sum_{\xi\in E}\xi^n(b+(n-1)a^2/2)$。
