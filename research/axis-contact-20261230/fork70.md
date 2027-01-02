# 低次目标有一个明显的一次因子时

## G4248a　退化阶和余长

继续 G4225b 的
$$
                V=Y X^2+Y^r,\qquad s=r-1\ge2 .
$$
这组曲线奇点通常记作 $D_{r+1}$。局部梯度理想是 $(XY,X^2+rY^{r-1})$。先用第二个关系把环写成 $1,X$ 两项，再模去 $XY$，有
$$
      \mathbb C[[X,Y]]/(V_X,V_Y)
         \simeq \mathbb C[[Y]]/(Y^r)\ \oplus\
                    X\,\mathbb C[[Y]]/(Y)
$$
作为 $\mathbb C[[Y]]$ 模。因此 $\mu_V=r+1$。右端表示直和分解，没有断言两个分量按环直积相乘。

## G4248b　算子的两个输出

取 $X,Y$ 权为 $s,2$，则 $V$ 权 $2r$，没有重因子。写
$$
   \mathcal M=2XY\partial_Y-(X^2+rY^s)\partial_X .
$$
它使权增加 $s$，并使 $X$ 幂的奇偶性翻转。对任意 $i,j\ge0$，
$$
  \mathcal M(X^iY^j)
        =(2j-i)X^{i+1}Y^j-r i X^{i-1}Y^{j+s}.
$$
$i=0$ 时末项按零处理。仍以 G4224 的行列式方程为对象，$R^mE$ 每个权次须属于 $\mathcal M$ 的像。反之各权都在像中即可取形式原像，理由同 G4238。
