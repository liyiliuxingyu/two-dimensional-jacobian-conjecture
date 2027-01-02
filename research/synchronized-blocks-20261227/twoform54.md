# 在活动分裂点同时比较函数与微分

## G2679a　固定一条局部逆支

取 G2676 的活动节点，要求 $s\ge2$，即对应指定树真正的分裂。仍记其归一化深度为 $x$，势为 $H$，候选位置深度为 $d$。由 G2674，
$$
                \frac d{d_c V}=\frac{x}{g_s H},\qquad
                         D=x/H\in\mathbb Z_{>0}.
$$
换底清除候选截断分母。候选方向的源坐标为 $\alpha_j$，变量为 $z$。在避开诸方向的小开盘上，按 G2166 选择一条具有选入轴点较早截断 $\psi$ 的逆支。令
$$
                        u=S^{x/(g_s H)}(W-\psi)
$$
并固定开根相位。从此在小盘内用 $u(z)$ 记极限函数。由 (2166) 和候选开根式，对不同的正常数 $C$ 有
$$
 \begin{aligned}
   |X|&\sim C |S|^{-1/(d_c V)}
                     \prod_j |z-\alpha_j|^{B_j/V},\\
   |u'(z)|&= C \prod_j|z-\alpha_j|^{xB_j/(\sigma H)} .
 \end{aligned}                                                \tag{2679}
$$
这里 $B_j,P_j$ 都按方向合计。

## G2679b　范数的第二种读数

将第一式代入 (2678)。共同截断之前的各因子只贡献常数与相应的 $X$ 次幂，当前方向多一个 $z-\alpha_j$。利用 $k^{\mathsf T}y/E=(U-V/n)/\sigma$，得到
$$
       |F|\,|S|^{1/(g_s H)}
          \ \longrightarrow\
              C\prod_j |z-\alpha_j|^{(B_j/H-P_j)/\sigma}.      \tag{2679a}
$$
在活动方向此指数为 $w r_j/H$，在其他方向为零。
