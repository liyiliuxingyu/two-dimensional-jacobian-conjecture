# 一般径向极限与另一组常数

## G1255a　高度的比例取超越参数

固定 $S=zY$，$z$ 为超越参数，在 $\overline{\mathbb C(z)}$ 上沿 $Y=\infty$ 作 Puiseux 展开。由 [G1239](../critical-20261221/tworays39.md) 两个横坐标均有界，记极限为 $x,r$。由第一目标立得
$$
                        A(x)=z^b A(r).                       \tag{1255}
$$
若它们非零，取 $P=t^b$，沿纵变量在无穷反演。$t$ 的两侧分支可不同。由 [G245a](../rulings-20261219/moving18.md)，设 $\ell(x)=A(x)^{1/b}$，选定根，$t$ 的首项为 $\ell(X)Y$。在一侧
$$
        Q=\sum_{j>1-b}v_jt^j-\frac{K G(X)}{b\,\ell(X)}t^{1-b}
                                     +O(t^{-b}),\qquad
       G'-\frac{A'}{bA}G=1 .                                 \tag{1255a}
$$
其中 $G$ 为多项式，各 $v_j$ 为常数。这里 $b\ge2$ 由 [G244b](../rulings-20261219/axis18.md) 或一般归约可取。即使 $b\mid a$，仍特意保留 $G$ 的所有系数。

## G1255b　第二个相等式

在另一侧选以 $\ell(R)S$ 为首项的 $\epsilon t$，$\epsilon^b=1$。先沿避开 $A=0$ 的路径延续 $\ell$，高次常数相同。也可在同一代数根分量内作两个代入。极限非根保证反演分母为单位，不发生更低幂次的提升。比较两边常系数部分后，由 $1-b$ 次项得
$$
      \epsilon\ell(x)=z\ell(r),\qquad
                              G(x)=zG(r).                    \tag{1255b}
$$
其中第一式只来自 $t$ 的选择，第二式用了 $\epsilon^{1-b}=\epsilon$。
