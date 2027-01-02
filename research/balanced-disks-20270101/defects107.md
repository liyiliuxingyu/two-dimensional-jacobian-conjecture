# 精确余核与一个有限判定

## G7185a　余核在两种情形的值

由 G7175 与 G7177，若 $\mathcal U=\mathbb C[P]$，则所有 $k\ge1$ 有
$$
      \dim\mathcal U_k^-=k,\quad\dim\mathcal U_k=k+1,\quad
                             \epsilon_k^-=\epsilon_k=k\delta .
$$
若 $\mathcal U=\mathbb C$，则 $\delta\ge1$，并且
$$
       \epsilon_k^-=1+k(\delta-1),\qquad \epsilon_k=k(\delta-1).
$$
特别 $\delta=1$ 时，在常数情形加宽空间的实际余核总为零，在生成元情形却逐层增加。不能只读指标来选择哪一种。

## G7185b　只解一次非齐次方程组

给出全部圆盘数据后，尝试
$$
             P=a_0 y^{B_0}+\sum_{j<B_0}p_j(x)y^j .
$$
每个 $p_j$ 为多项式。在无穷取任一新盘，记中心为 $b$，尺度为 $\theta$。按 $y-b$ 展开，有界条件使 $h$ 次系数的极指数至多 $-h\theta$。换回 $y$ 后
$$
      \deg p_j\le\max_{j\le h\le B_0}
                        \{-h\theta+(h-j)\nu(b)\}.
$$
$b=0$ 时只取 $h=j$。负上界迫使相应系数为零。故只须有限多个未知量。各特殊底值的自由变量代入要求全部严格正指数系数为零，给有限线性方程。若无解，G7183 排除了所有高层。若有解，其不确定性只有常数。
