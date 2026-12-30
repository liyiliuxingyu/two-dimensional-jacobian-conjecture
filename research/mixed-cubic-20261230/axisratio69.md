# 另从真轴上的两个导数出发

## G4189a　不再固定三次

以下只使用 [G3927](../volume-form-20261230/statement66.md) 中反向方程给出的面和函数。固定 [G3850](../double-model-20261230/trueaxes65.md) 的初始平面图及初始首一多项式
$$
     D_0(Z)=\prod_i(Z-\alpha_i)^{m_i},\quad
       \sum m_i=a,\quad \alpha_i\ne0 .
$$
根互异地列出。补入的真轴 $R_i$ 是互不相交的仿射直线，体积形式 $\omega=dV\wedge dU$ 沿它的零阶为 $m_i$。初始图另一块是
$$
          u_0 S_0=D_0(f_0),\qquad R_i:\ u_0=0,\ f_0=\alpha_i.
$$
取 $t=S_0$ 为轴参数，写 $P_i(t)=V|_{R_i},\ Q_i(t)=U|_{R_i}$。按 [G3853](../double-model-20261230/imagelimits65.md) 的次数计算，在该处两个目标次序换回本卷次序，有
$$
                      \deg P_i=qL,\qquad\deg Q_i=pL .
$$
只在明确代入时使用这对次数。局部论证只需二者非常值。

## G4189b　所求限制

令
$$
          \rho_i(t)=Q_i'(t)/P_i'(t),\qquad
          B_i=\deg P_i'-\deg\gcd(P_i',Q_i').
$$
$B_i$ 为 $\rho_i$ 在有限点的极阶之和。若两个导数都为零，必须先约去公共因子。下面在光滑点以局部梯度理想的长度控制极阶，再回到面自身的奇点。
