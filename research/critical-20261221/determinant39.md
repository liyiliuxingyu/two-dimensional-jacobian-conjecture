# 移动逆像的行列式方程

## G1221a　带符号的极阶

在 $v\in T$ 固定局部参数 $z$，令 $\partial=z\,d/dz$，用 $\rho(f)=-\operatorname{ord}_v(f)$，$\rho(0)=-\infty$。则 $\rho(\partial f)\le\rho(f)$，若 $\rho(f)\ne0$ 且 $f\ne0$ 取等。写
$$
 (i,j,r,s)=(\rho(X),\rho(Y),\rho(R),\rho(S)),\qquad
          N=ai+bj=ar+bs>0 .                                 \tag{1221}
$$
第二个等号来自 $P(c)=P(d)$，因四极阶严格为正，两个代入的最高项都唯一。令 $U=P(c_t)=P(d_t)$。常数项 $\partial U|_{t=0}$ 的极阶恰为 $N$。

## G1221b　消去另一个坐标

令点号表示 $d/dt$。对两条形式曲线分别用链式法则并除去同一个 $K$，得
$$
   J=\det(\dot c_t,\partial c_t)=\det(\dot d_t,\partial d_t)
      =\begin{cases}\partial Y & (e=(1,0)),\\
                    -\partial X & (e=(0,1)).
        \end{cases}
$$
于是
$$
 \begin{aligned}
   (\partial U)\dot R_t&=(\partial R_t)\dot U+P_Y(d_t)J,\\
   (\partial U)\dot S_t&=(\partial S_t)\dot U-P_X(d_t)J .
 \end{aligned}                                                \tag{1221a}
$$
直接把 $\dot U=P_X(d_t)\dot R_t+P_Y(d_t)\dot S_t$ 代入即可核对符号。关键在于 $J$ 与 $t$ 无关。在右端，除了已知的 $\dot U$，没有对 $t$ 求导的未知量。虽然 $Q$ 的代入可能有很高的极阶，它不参加下一步估计。
