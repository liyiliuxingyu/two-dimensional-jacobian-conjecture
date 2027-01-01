# 从最小高度的全部许可项开始

## G7088a　固定本段的假设

在 [G247](../rulings-20261219/rectangle18.md) 的普通矩形上，记两目标为 $F,G$，两乘子为 $u,v>1$，$S=u+v$，纵次为 $uB,vB$。沿用 [G7032](../paired-branches-20270101/diskspace105.md)、[G7052](../paired-branches-20270101/rationalweight105.md) 在每个底值的圆盘。末组坐标为 $y=b_i+w^{\rho_i}Y$，$\nu$ 取 $w$ 的最高指数，组质量 $m_i$，高度 $E_i$。空间 $\mathcal V_t$ 同时要求全部圆盘上 $\nu_i(P)\le tE_i$。设 [G7060](../paired-branches-20270101/sharpergcd105.md) 的公因数为 $g_0$。

本段假定 [G7061](../paired-branches-20270101/indexdefects105.md) 的分歧差 $\Delta=0$，且每条正轨道 $O$ 都有 $z=g_0$。令
$$
  W=\mathcal V_{1/g_0},\qquad
  N=m_O/g_0,\qquad q=\lfloor N/s\rfloor,\qquad R=N-sq .
$$
这里 $r$ 是中心轨道长度，$rE=g_0/s$，$r\rho=r+Sg_0/s$。各 $r,N,s,q,R$ 都随轨道取值。由 [G7042](../paired-branches-20270101/positiveperiod105.md)，$(s,N)=(s,Sg_0)=1$。

## G7088b　共用的一维与各自独立的低项

记 $D=\sum_O q$，只取正轨道。由 [G7086](../paired-branches-20270101/rationalpencil105.md)，$W$ 维数为 $D+2$，其中有一维常数、一维共用最高项及每轨道的 $q$ 个独立低项。选取满纵次的 $P\in W$，即 $\deg_y P=B/g_0$。可以使每一代表中心的归一剩余都为
$$
                  Y^R T_O(Y^s)
$$
且 $T_O$ 次数 $q$、常数项非零、无重根。这些都是有限多个非空开条件。一般值 $\lambda$ 的 $P=\lambda$ 几何整，光滑完备模型 $C$ 亏格零。这里使用 [G7076](../paired-branches-20270101/minimalfull105.md) 和 [G7086](../paired-branches-20270101/rationalpencil105.md) 的手写几何推导，下文将另核其亏格。
