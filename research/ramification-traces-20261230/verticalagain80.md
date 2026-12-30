# 竖直公共偏导的第二种长度计算

## G5013a　用两种消元顺序计算

回到 [G4956](../shift-relations-20261230/quadraticagain79.md) 的条件模型。对一次分支也用 [G4957](../shift-relations-20261230/centerreview79.md) 的 $B=D/A,\ p=k+2rB+3hB^2$，并记
$$
       g=\gcd(V_X^\circ,U_X^\circ),\qquad \alpha=\deg A,\quad
                 \kappa=\deg_\infty p.
$$
圈表示 $w=b^2-cb^4,\ X=2/b$。由 [G4959](../shift-relations-20261230/quarticcurve79.md)，$g(0)\ne0$，商环 $K[w,X]/(V_X,U_X)$ 的维数为 $\deg g$。这只用 $A'(0)h'(0)=1$ 和 $k(0)=-4/A'(0)$ 等两种分支共有的条件。

先保留 $w$。若 $A$ 为单位，商中代入 $X=B$ 即可。若 $A=0,\ D\ne0$，该底点贡献零。若 $w=0$，因 $U_X(0,X)$ 为非零常数，贡献也为零。只有 $A,D$ 在非零点的公共根需要再算。

## G5013b　直接提出局部公因子

在此类公共根处，设局部参数为 $u$，则 $A$ 为 $u$ 乘单位，$h$ 为单位，$B$ 正则。令 $M=O[X]/(U_X)$，$O$ 是底的局部环。这是秩二自由模，并有正合列
$$
 0\longrightarrow M/(X-B)M
     \xrightarrow{\ \cdot u\ } M/u(X-B)M
     \longrightarrow M/uM\longrightarrow0 .
$$
左端单射来自 $M$ 上乘 $u$ 单射。故该点贡献 $\operatorname{ord}p+2$。即使 $p$ 在此不消失，两个长度也不能忽略。
