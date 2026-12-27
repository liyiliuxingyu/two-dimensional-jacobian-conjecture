# 混合分量的远支幂和

## G2220a　保留近支修正

假定 $N\nmid H_0$。取 (2219a) 的 $u^{H_0}$ 项，按 (2218) 得
$$
        \boxed{\quad
          \sum_{\rho\in I}D(\rho)=(a_0+S_j)D(1)
                                   \quad(1\le j\le B).\quad} \tag{2220}
$$
右侧较低次项因另乘正次 $x$，在此阶无贡献。若 $D(1)\ne0$，则
$$
          S_1=\cdots=S_B=
              \sum_{\rho\in I}\left(\frac{D(\rho)}{D(1)}-1\right).
$$
纯远时右边为空和。若 $D(1)=0$，只得 $\sum_{\rho\in I}D(\rho)=0$，不对 $S_j$ 作除法。若 $N\mid H_0$，该阶本身为整幂，投影不再给 (2220)。

## G2220b　至少有多少种远端首值

设 $C$ 非空且 $N\nmid H_0,\ D(1)\ne0$。记 $R$ 为 $c_i=1$ 的标号数，$l$ 为不等于一的互异 $c_i$ 个数。由 [G2210](../boundary-orders-20261226/degrees50.md) 有 $l>0$。若 $l<B$，则对 $j=1,\ldots,l$，
$$
                  0=S_{j+1}-S_j=\sum_{c\ne1}m_c(c-1)c^j,
$$
其中 $m_c$ 为首值 $c$ 的重数。Vandermonde 可逆，与 $m_c>0$ 矛盾。故 $l\ge B$。若公共幂和为 $R$，则对 $j=1,\ldots,B$ 有 $\sum_{c\ne1}m_c c^j=0$，从而 $l\ge B+1$。

另一个直接结果是每个整数组 $1\le k\le B$，
$$
        \sum_{i\in F}(c_i-1)^k=(-1)^k(b_0-S_1).
$$
这是把常数项与其余二项式项分开所得，重数从始至终按远标号计。
