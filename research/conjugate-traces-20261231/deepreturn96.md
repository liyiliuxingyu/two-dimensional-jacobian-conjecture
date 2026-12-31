# 一次算出所有被省子盘的投影

## G6323a　相同的首差控制更深各层

仍设 $F\ne K$，但 $j<h$。令
$$
     b_*=b_j,\quad \gamma=\alpha_{j+1},\quad
     b_*\gamma=n_*/e_*,\quad (n_*,e_*)=1 .
$$
沿 [G6218](../omitted-exponents-20261231/firstlost95.md)、[G6233](../omitted-exponents-20261231/matchboth95.md)，记下层第 $j$ 盘的活动片数为 $a$，返回为 $a$ 轮换 $J$，盘边为 $J^{u_*}$。任取 $i>j$ 的一份子盘。其活动片沿内部路径接回第 $j$ 盘，都投到这 $a$ 张片之内。其盘群在下层平凡。

在第 $i$ 盘边固定随动偏移，令 $T$ 负转 $b_i$ 周。和第 $j$ 项截断相差
$$
                c_* T^\gamma+o(|T|^\gamma),\qquad c_*\ne0,
$$
当 $i=j+1$ 时把误差中的盘边半径改成充分小的固定比例。对整个回路，该差在第 $j$ 盘的下层无穿孔环带内，负绕 $b_i\gamma$ 周。故在下层作用为
$$
              J^{b_i/b_*-u_* b_i\gamma}
                    =J^{(b_i/b_{j+1})(e_*-n_*u_*)}.
$$

## G6323b　只取这一幂的一个轨道

由 [G6188](../residual-sheets-20261231/suffixtransport94.md)，上层返回传递置换盘群的非平凡轨道。每个这样的轨道投到一个点，故全体活动片投到上式的一条轮换。其长度不依赖选取的相位。[G6236](../omitted-exponents-20261231/lastchild95.md) 正是 $i=j+1$ 的情形。
