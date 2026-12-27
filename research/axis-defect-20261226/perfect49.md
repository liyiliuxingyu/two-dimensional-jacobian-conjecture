# 自由性与两个层次的对偶

## G2023a　先在光滑底上工作

$S$ 在 $H$ 上自由，秩为 $\mu$。事实上 $S$ 在 $H$ 上有限，$F,G$ 在 $S$ 中互素。$S/FS$ 在 $\mathbb C[[y]]$ 上有限无挠，因为 $G$ 模 $F$ 不是零因子。故它自由，秩为 $\mu$。提升其基到 $S$，由 Nakayama 引理得到生成元。任何 $H$ 系数的关系模 $x$ 为零，故系数都能除以 $x$。因 $F$ 不是零因子，可以无限次重复，关系只能平凡。于是 $A$ 在 $B$ 上自由，$A'$ 在 $C$ 上自由，且 $A\subset A'$。

存在一个 $H$ 线性泛函 $\lambda:S\to H$，使 $(u,v)\mapsto\lambda(uv)$ 为完美配对。用 [G1962](../slice-differences-20261226/pairing48.md) 的差商行列式，定义 $\operatorname{Hom}_H(S,H)\to S$。同一伴随矩阵论证给 $S$ 线性。将底的极大理想 $(x,y)$ 置零，G1962b 的两个幂与行列式证明只用 $S/(F,G)$，故存在泛函映到单位。两端同秩自由，遂为同构。取一的逆像为 $\lambda$。基变换后仍得 $A/B$ 和 $A'/C$ 的完美配对，记号不变。

## G2023b　目标曲线上的一个泛函

令 $r=\deg_y f$，在 $B$ 的基 $1,y,\ldots,y^{r-1}$ 上取最后一项系数为 $\omega:B\to R$。则 $\omega(uv)$ 的矩阵在反对角线上为一，之前全为零，故配对完美。将它延拓到底的分式域 $K$ 上，$B$ 的对偶就是 $B$。$C$ 的对偶是 $\mathfrak c$，因为 $\omega(aC)\subset R$ 等价于 $\omega(aC B)\subset R$，即 $aC\subset B$。由格的对偶等长，
$$
           \ell(B/\mathfrak c)=\ell(C/B)=\delta,\qquad
                          \sum_i c_i=2\delta .
$$
这里和下文都可取 $R$ 上一组基使子格对角化来验证对偶等长。
