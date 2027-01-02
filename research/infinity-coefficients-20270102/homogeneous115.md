# 正边本身已给一个精确多项式对

## G7812a　取掉所有低层

置 $T=X^ns^u$，定义
$$
            F^\circ=X\phi(T),\qquad G^\circ=Xs\psi(T).
$$
由 [G7808](setup115.md) 的微分式约去 $np$，有 $\phi\psi+T(u\phi\psi'-v\phi'\psi)=\lambda$。直接对 $X,s$ 求导，
$$
      F^\circ_X G^\circ_s-F^\circ_s G^\circ_X
       =X\big((\phi+nT\phi')(\psi+uT\psi')
                  -uT\phi'(\psi+nT\psi')\big)=\lambda X .
$$
这里撇号为 $T$ 导数。该构造复核了 [G7465](../mixed-primitives-20270102/tilting110.md) 的符号，也给出一对可以立即终止的基准解。

## G7812b　偏离几何要求的位置

两个目标在 $X=0$ 上都为零。最高列是 $s^{mu},s^{mv}$，因为 $ub+1=mv$。它们与 [G7808](setup115.md) 的几何列差了 $(1-s)^u,(1-s)^v$。缺失因子记录了原线的另一组极限根，不能在检验几何来源时删去。

以下用保持 $\lambda X$ 的形式换元补回这两个因子。能否仍为多项式是另一项必须证明的性质。基准解自身的第一图行列式在 $X=0$ 消失，不是原平面的反例。
