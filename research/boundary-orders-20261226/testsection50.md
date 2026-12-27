# 任意截断曲线对各轴的探测

## G2145a　更换取范数的函数

在同一块上取任一多项式 $P_0(X)$，$P_0(0)=0$，设
$$
    H=Z-P_0(X),\quad
    r_i^*=\min\{e_i,\operatorname{ord}_\rho(P_i(\rho)-P_0(\rho^{a_i}))\}.
$$
$P$ 为轴点时用 $r_P^*=r_{i(P)}^*$。轴点处 $H$ 的阶为 $r_P^*$。若 $r_P^*<e_P$，首系数是非零常数。若 $r_P^*=e_P$，首系数是 $v_P$ 减常数，模与 $|S|^{1/D_P}$ 同阶。后者在一般大值下不会消失。

记 $J$ 遍历本块的非轴零点 $H=0$。它们到目标的高度记为 $W_J$，也趋于零。确实 $X\to0$ 时 $Z=P_0(X)\to0$，用 (469a) 即可。令 $U_0(X)=U(X,P_0(X))$。若没有极点就没有这样的 $J$。若极阶为 $d_*>0$，则解 $U_0=S$ 在小盘内均单纯，且 $X U_0'(X)\sim-d_* S$。因此这些零点在固定 $S$ 的曲线上单纯，$W$ 是它们的局部坐标，且
$$
           \left.\frac{dH}{dW}\right|_J
                 =\frac{X U_0'(X)}{\gamma S}\ \longrightarrow\
                         -d_*/\gamma .                         \tag{2145}
$$
这里用的是 $dX/X\wedge dH=dX/X\wedge dZ$。

## G2145b　零点总数

在外边界 $H=-(pL_0/\gamma) W+o(1)$ 一致成立。$\operatorname{Norm}(H)$ 的绕数为 $n_c$，将每个零点按其在源上的阶数计有
$$
                   \#\{J\}+\sum_P r_P^*=n_c .
$$
把全部 $d_c$ 块相加得到
$$
       \max\{0,-\operatorname{ord}_{X=0}U_0\}
                         =p L_0-\sum_i r_i^* f_i d_i .
$$
若 $U_0$ 恒零，左侧按零计。该式也说明同一组每块含有相同数目的 $J$。
