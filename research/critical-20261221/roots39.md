# 四点上的二次插值条件

## G1219a　归一化不移动原点

把 (1216)、(1217) 的三个多项式各除以本身的首系数，算子除以 $e_*$ 的首系数。利用 $d_*^2,e_*f_*$ 首项相同，再只作非零缩放使算子为 $T=x\partial_x$。得到
$$
 \begin{gathered}
        d^2=ef+x f',\qquad (x+b)f=(e+m x+n)d+\alpha x d',\\
       \deg d=3,\quad \deg e=2,\quad \deg f=4,\qquad f(0)\ne0 ,
 \end{gathered}                                                \tag{1219}
$$
其中 $d,e,f$ 首一。原变量与 $x$ 的关系为 $t=\lambda/x$，$F(t)$ 为 $t^4 f(x)$ 的非零常数倍。另由 $F'(t)^k L(t)^{k-2}$ 在底值处恒定，得
$$
              f'(x_i)^k=\theta x_i^{3k-2}\quad(f(x_i)=0)     \tag{1219a}
$$
且 $\theta\ne0$。确实原导数正比于 $t^2 f'(x_i)$，$L$ 正比于 $t$。

## G1219b　消掉各根处的平方根选择

对 (1219) 的第一式求导，在每个 $x_i$ 有
$$
       2 x_i d'(x_i)/d(x_i)=e(x_i)+1+x_i f''(x_i)/f'(x_i).
$$
由第二式消去导数，故 $xf''/f'$ 在四根上的插值多项式至多二次，二次项为 $-1-2/\alpha$。由拉格朗日插值，
$$
  \sum_{i=1}^4\frac{x_i f''(x_i)}{f'(x_i)^2}=0,\qquad
  \sum_{i=1}^4\frac{x_i^2 f''(x_i)}{f'(x_i)^2}
                              =-1-2/\alpha .                  \tag{1219b}
$$
两式是必要条件，没有反向恢复 $d$ 的保证。
