# 用交数与导子两次核对线性项

## G2062a　从有限局部式求和

记 $S_\gamma$ 为目标像 $\gamma$ 在仿射部分的导子指数总和，由 G319，
$$
 \begin{gathered}
         U=(p-1)(q-1),\quad S_{\mathcal E}=U,\quad
         S_{\mathcal B,\mathcal E}=NU-1,\\
         S_{\mathcal B}=N S_{\mathcal B,\mathcal E}-(N-2).
 \end{gathered}
$$
差商结式在一个参数处的阶为该支的导子指数，因另一支给出分支交长，同支除去参数差后的长度为该单支导子指数。这也可由 G2033a 的极式把 $f_y$ 的阶减去第一坐标导数阶得到。

令 $R_\gamma$ 为 $\gamma$ 的完整拉回除子。则
$$
        \boxed{\quad W_C=nD_C+\ell_C S_\gamma
                              -I_{\rm fin}(C,R_\gamma-C).\quad} \tag{2062}
$$
事实上，在每个普通支上按 G2033b 推导，对整个约化目标方程用相应分析支的导子指数替换 $2\delta$，其余步骤不变。源上用 $C$ 在该点的全部支作 $U$，乘积求导式保留补除子。对每条目标分析支，所有在该参数上的本分量局部次数之和恰为 $\ell_C$。求和时源导子贡献为 $2\delta_{\rm fin}(C)$，行列式贡献为 $nD_C$。得证。

## G2062b　两种补除子

令 $\mathscr C_{\mathcal E},\mathscr C_{\mathcal B}$ 表示相应全部剩余分量之和，$\mathcal Q$ 按加法延拓。则
$$
 \begin{aligned}
  I_{\rm fin}(C,R_{\mathcal E}-C)
      &=A_C+\mathcal Q(C,\mathscr C_{\mathcal E})-\mathcal Q(C),\\
  I_{\rm fin}(C,R_{\mathcal B}-C)
      &=(n+1)D_C+\mathcal Q(C,\mathscr C_{\mathcal B})-\mathcal Q(C).
 \end{aligned}
$$
每行只取该行像上的 $C$。没有混用像曲线，故 G2059 的共有标号数均为零。第二行的系数必须是 $n+1$，若写成一便会漏掉 $nD_C$。
