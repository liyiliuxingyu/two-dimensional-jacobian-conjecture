# 在二次曲线上直接积分

## G6106a　有理参数

令
$$
 \begin{gathered}
   Z=(H-q)/(H+q-1),\quad a=q/(q-1),\quad
    C=(2q-1)^2/(q(q-1)),\\
   x=d/(2q+d-1),\quad
             \alpha=d/(q+d-1),\quad \nu=\alpha+(q-1)x .
 \end{gathered}
$$
则
$$
     H=\frac{q+(q-1)Z}{1-Z},\qquad
     w=\frac{CZ}{(1+a Z)(1+Z/a)},\qquad
            \frac{dw}{w^2}=\frac{1-Z^2}{C Z^2}\,dZ .
$$
原点处 $w,Z$ 的一次系数互相可逆，分数次幂均在单位常数项处取二项式级数。

## G6106b　一个负整数幂和两个二项式

把 G6105 的对数导数减去 $q/w$ 再乘 $dw/dZ$，通分后恰为
$$
                -\frac qZ+\frac{a\alpha}{1+aZ}
                                -\frac{q-\nu}{x-Z}.
$$
故由首项确定
$$
       g/w^q=C^{-q} Z^{-q}(1+aZ)^\alpha(1-Z/x)^{q-\nu}.
$$
这独立给出所用形式解的全部系数。也可从这里对 $H$ 的另一支作同样变换，代入 [G6024](../critical-products-20261231/rationaloperator92.md) 的算子检查。换元的三条有理恒等式在 [rationalpower93.py](rationalpower93.py) 中直接约分。
