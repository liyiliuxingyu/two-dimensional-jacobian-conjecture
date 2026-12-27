# 在轴像的正规化上拉回整元商

## G2479a　一个有限长度的商

在 (2474) 全部式子中代入 $x=P(t),\ y=Q(t)$，仍记为 $D,U,V$。记
$$
  B_\Gamma=\mathbb C[t,w]/(D),\qquad
  A_\Gamma=A_0\otimes_{\mathbb C[x,y]}\mathbb C[t] .
$$
作为 $\mathbb C[t,w]$ 模有短正合列
$$
 0\longrightarrow B_\Gamma\longrightarrow A_\Gamma
   \longrightarrow \mathbb C[t,w]/(U,V)\longrightarrow0 .    \tag{2479}
$$
右端由 G2476 的商作基变换得到，先只知右正合。$U,V$ 生成的理想也是 $P(t)-\nu_X(w),Q(t)-\nu_Y(w)$ 生成的理想。两式次数 $p,q$，由 G2478 顶齐次部分无射影公共根。因此商的复维数恰为 $pq$，由平面 Bézout 含重数计。

## G2479b　为什么左端仍然单射

$D$ 关于 $w$ 的次数为 $3q=M$，且首系数为非零常数。确实 (2474) 总次数至多 $3q=2p+1$，令目标最高部分为零，若 $w$ 的最高系数消失，就有公共首根。具体地，模最高次取 $w=1,\ t=0$，若 $V_q\ne0$，可取 $\kappa=U_p/V_q$ 恢复这根。若 $V_q=0$，则 $U_p=0$，二次式 $B_*=0$ 的任一根也给 $A_*=0$。都违反 (317b)。故 $B_\Gamma$ 在 $\mathbb C[t]$ 上自由秩 $M$。$A_\Gamma$ 一般秩也为 $M$，由 G325。一般点上右端为零，左箭头为同构，故其核为挠模，只能为零。
