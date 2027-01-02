# 临界曲线和竖直方向的偏导

## G4959a　参数化及填补点

由 $c\ne0$，在 $\mathcal J=0$ 上 $X$ 可逆，置
$$
                       X=2/b,\qquad w=b^2-cb^4.
$$
它给出 $K[w,X]/(\mathcal J)\simeq K[b,b^{-1}]$，逆为 $b=2/X$。用上标圈表示这一限制。由 [G4782](../adjacent-coefficients-20261230/generator77.md) 或 [G4784](../adjacent-coefficients-20261230/otherview77.md)，$V^\circ,U^\circ$ 实际都属于 $K[b]$。

同样 $V_X^\circ,U_X^\circ$ 也是多项式。因 $A,D,h,r$ 都被 $w$ 整除，$2AX-2D$ 和 $3hX^2+2rX+k$ 的负幂在代入后消失。特别
$$
             V_X^\circ(0)=0,\qquad
             U_X^\circ(0)=12h'(0)+k(0)=8/A'(0)\ne0 .
$$

## G4959b　公共零点的完整长度

令 $g=\gcd(V_X^\circ,U_X^\circ)$，取首一。$g(0)\ne0$。因行列式恒等式给出 $\mathcal J\in(V_X,U_X)$，
$$
          K[w,X]/(V_X,U_X)
            \simeq K[b,b^{-1}]/(g)
            \simeq K[b]/(g).
$$
故左边的向量空间维数为 $\deg g$。这里保留全部幂零元。若只对互异交点计数，将无法由结果式的次数推出同一个数。

后面需要 $\deg g$ 的精确值。下一章先给出一个较弱、能单独排除情形 II 的估计。
