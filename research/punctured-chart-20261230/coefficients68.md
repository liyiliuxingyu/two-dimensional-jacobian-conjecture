# 改变次数后的同一二次约束

## G4102a　先不代入次数

取 $n,\alpha$ 为独立参数，仍用 $B$ 的指数 $\beta=\alpha-1/3$。计算 G4087 的 $D=G^2Y/2+GZ$。因这一步只下降一次，在 G4086 中用
$$
 \begin{array}{c|c|c|c}
    &\theta&D_n^{\rm in}&D_{n-1}^{\rm in}\\\hline
 Y&\alpha-1&b&-2b\\
 Z&\beta&-bd+2be&2bd-e
 \end{array}
$$
得到两行输入的降阶系数。合并后
$$
 \begin{aligned}
      D_{n-1}+2bD_{n-2}&=-n\Delta/2,\\
      D_n-bD_{n-2}&=(3n-3\alpha-1)\Delta/6,\qquad
                   \Delta=bd^2-4bde+e^2 .
 \end{aligned}
$$
[residual68.py](residual68.py) 逐式通分核实，见[记录](residual.log)。由第一行 $\Delta=0$。

## G4102b　进入剩余四行

在 $G\ne0$ 的假设下再用 G4089 的缩放。得到
$$
     G=1+ut,\qquad b=\frac{u^2}{4u-1},\qquad
     c=\frac{12wu+6hu-3w-2h+12u-2}{6}.
$$
最后一式由 $c=-D_{n-2}$。仍取 $z_3=c_3/(c_0\alpha)$，由 $[t^{n-2}]J_3=0$ 唯一确定。后面仍只用 G4091 的三条一次式。
