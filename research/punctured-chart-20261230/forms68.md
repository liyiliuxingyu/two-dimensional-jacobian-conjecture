# 在第三张平面上写出两个行列式

## G4054a　平移和反对称坐标

以下 $S,T$ 为 G4050 的平面坐标。置
$$
   Q=S+T-g_1,\qquad A=S-T,\qquad
   L_0(S,T)=Sx=S^k Q-\sum_{j=2}^{k-1}g_j S^{k+1-j}
                               +\delta S+\alpha .
$$
$L$ 是补线，$L_0$ 是多项式。由 $b=1/S$ 和 $w$ 的公式，$\eta=-S^{k-3}dS\wedge dT$。由 G4051，$e=m=k-3$，故
$$
      \omega=c_1 L_0^m dS\wedge dT,\qquad
      H=-\left(\frac{L_0(T,S)}{L_0(S,T)}\right)^m.
$$
在两行中分别代入 $F=f-1$ 和 $F=b(f-1)$，都给出 $\Omega=c_2(T-S)dS\wedge dT$。所有 $c_i$ 均非零。

## G4054b　多项式次数

由 $Z\setminus L$ 是开平面，$V,W,U$ 限制后均为多项式。记 $D_-=U-U^\iota$，$D_+=U+U^\iota$。行列式均相对于 $S,T$，则
$$
\begin{aligned}
     \operatorname{Jac}(V,W)&=c_2(T-S)W,\\
     \operatorname{Jac}(V,D_\pm)
        &=c_1\big(L_0(S,T)^m\mp L_0(T,S)^m\big).
\end{aligned}
$$
特别反不变部分的右边最高齐次项为
$$
                  c_1(S+T)^m(S^{km}+T^{km}).
$$
它在 $S=T$ 不为恒零，在 $S+T=0$ 的零阶恰为 $m$，因 $km$ 为偶数。
