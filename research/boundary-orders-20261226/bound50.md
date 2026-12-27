# 外积给势函数的上界

## G2154a　把每块上的目标值写成一个函数

若一块取满，沿 $S$ 的大圆延拓，同一组各块均有唯一取满高度。取满指各轴像高度的分数幂级数恒等且次数计满，故可作这种延拓。选定一块上 $S^{1/g}$ 的值，用它标记大圆下的 $g$ 块。它可以用 G468c 的共同开根表示。具体地，在每个末中心之外除去
$$
               |Z-P_r(Y^q)|\le C_0 |Y|^{E_r}
$$
的小盘，$C_0$ 取充分大。利用 $U-s_0$ 关于 $Z$ 的近零根分解，取其首部单位的一个根，各中心外按
$(Z-P_r(Y^q))^{m_r}$ 乘近一单位开根。再用 $(1-s_0/U)^{-1/g}$ 的近一根，得到固定的单值 $\mathcal T$，$\mathcal T^g=U$。此处只在 $|U|$ 充分大处使用。它将各连通部分一一区分，选择初相位使上述标记相容。

因此对每一部分取相应目标高度可写为
$$
       \Theta(\mathcal T)=\Psi(S)+W_*(S)/S,\qquad
                  \mathcal F=U(V-\Theta(\mathcal T)).
$$
$\Theta$ 是在 $\mathcal T=\infty$ 收敛的 Laurent 级数，因 $S$ 走 $g$ 周后两项都回到自身。大圆保持各末线，故 $y_r,p_r$ 等在同步延拓时不变。由 (2153b)，在深度 $d$ 的一般测试曲线上，$\mathcal F$ 对 $Y$ 的阶是 $H(v)$。确实 $U$ 极阶为 $g\Phi(v)$，代入即可。

## G2154b　沿一般测试曲线求导

先取树上开边内的整数深度 $d$，写 $Z=P(Y)+Y^d z$，$P$ 是共同平移。令 $v$ 为测试点，$M_v$ 为下方 $m_r$ 之和。对一般 $z\ne0$，由根分解，
$$
    U=Y^{-g\Phi(v)} c_0 z^{gM_v}(1+O(Y)),\qquad c_0\ne0.
$$
此处共同平移可以保留到开边下一节点之前，使式子在整个开边使用同一中心。$Y$ 固定时参数 $z$ 改变。在 $(Y,z)$ 坐标中计算
$$
       \left.\partial_z\mathcal F\right|_{U}=
            \frac{q\gamma UY^d}{Y U_Y}
            \sim-\frac{q\gamma}{g\Phi(v)}Y^d .                \tag{2154}
$$
$U_Y$ 保持 $z$ 固定。另有
$$
 \left.\partial_z\right|_U=
  \partial_z-\frac{U_z}{U_Y}\partial_Y
       =\partial_z+
          \left(\frac{M_v}{\Phi(v)z}+O(Y)\right)Y\partial_Y .
$$
该算子不降低 $Y$ 阶，所以 $H(v)\le d$。经 G2151b 及连续性，这在所有深度成立。若 $H(v)<d$，写 $\mathcal F\sim Y^{H(v)}A(z)$，则
$$
               A'(z)+\frac{M_v H(v)}{\Phi(v)z}A(z)=0 .
                                                               \tag{2154a}
$$
